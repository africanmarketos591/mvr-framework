// Which published release production must be serving. No dependencies, no network.
//
// Release records are release-evidence/<dir>/deployment.json (to 14 November 2026) or
// release-evidence/<dir>/deployment-verification.json (from 15 November 2026). Each names the provider version it
// deployed and the version it replaced (rollback_version). Order comes from those links first: a release that a
// later published release replaced is never the newest, whatever its timestamp says. verified_at is written by the
// release machine's clock, which has been wrong (see release-evidence/2026-12-05-harness-truth-1/README.md), so time
// only orders releases that no published link connects. Where deployment-time.json records the provider's own
// deployment time for the same version, that time is used instead of verified_at.
import fs from 'node:fs';
import path from 'node:path';

const RECORD_FILES = ['deployment-verification.json', 'deployment.json'];

export function loadReleases(repo) {
  const root = path.join(repo, 'release-evidence');
  return fs.readdirSync(root).sort().flatMap(dir => {
    const file = RECORD_FILES.map(name => path.join(root, dir, name)).find(candidate => fs.existsSync(candidate));
    if (!file) return [];
    const record = JSON.parse(fs.readFileSync(file, 'utf8'));
    const timeFile = path.join(root, dir, 'deployment-time.json');
    const provider = fs.existsSync(timeFile) ? JSON.parse(fs.readFileSync(timeFile, 'utf8')) : null;
    return [toRelease(dir, path.relative(repo, file).split(path.sep).join('/'), record, provider)];
  }).filter(Boolean);
}

export function toRelease(dir, file, record, provider = null) {
  if (!record?.deployment_revision || !record?.verified_at) return null;
  const providerTime = provider && provider.provider_version_id === record.provider_version_id && Number.isFinite(Date.parse(provider.provider_created_on)) ? provider.provider_created_on : null;
  return {dir, file, revision:record.deployment_revision, version:record.provider_version_id || null, rollback:record.rollback_version || null,
    time:Date.parse(providerTime || record.verified_at), time_source:providerTime ? 'provider_created_on' : 'verified_at'};
}

// The newest release: among releases no other published release replaced, the latest by time.
export function newestRelease(releases) {
  const replaced = new Set(releases.map(r => r.rollback).filter(Boolean));
  const heads = releases.filter(r => !(r.version && replaced.has(r.version)));
  return [...heads].sort((a, b) => b.time - a.time || (a.revision < b.revision ? 1 : -1))[0] || null;
}

// Why a served revision is or is not the one production should serve.
export function servingVerdict(served, releases, expectedRevision = newestRelease(releases)?.revision) {
  if (served === expectedRevision) return {ok:true};
  const record = releases.find(r => r.revision === served);
  if (!record) return {ok:false, reason:'production serves ' + served + ', which has no published release record; the newest release record is ' + expectedRevision};
  const successor = releases.find(r => record.version && r.rollback === record.version);
  return {ok:false, reason:'production serves ' + served + (successor ? ', which ' + successor.revision + ' replaced' : ', an older release') + '; the newest release record is ' + expectedRevision};
}
