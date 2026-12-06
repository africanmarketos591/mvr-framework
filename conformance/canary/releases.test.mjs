// Offline tests for the canary's release ordering: node --test conformance/canary/releases.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {loadReleases, toRelease, newestRelease, servingVerdict} from './releases.mjs';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const rec = (revision, version, rollback, verified_at) => ({deployment_revision:revision, provider_version_id:version, rollback_version:rollback, verified_at});
const build = rows => rows.map(([dir, record, provider]) => toRelease(dir, dir + '/deployment-verification.json', record, provider));

test('a release replaced by a later published release is never the newest, even when its clock reads later', () => {
  const releases = build([
    ['a', rec('r.1', 'v1', 'v0', '2026-11-19T11:00:00Z')],
    ['b', rec('r.2', 'v2', 'v1', '2026-11-19T06:00:00Z')], // release machine clock behind
  ]);
  assert.equal(newestRelease(releases).revision, 'r.2');
});

test('unlinked chains are ordered by time, and the provider deployment time beats a wrong local clock', () => {
  const releases = build([
    ['old', rec('old.1', 'o1', 'gap', '2026-11-29T14:00:00Z')],
    ['new', rec('new.1', 'n1', 'gap-2', '2026-11-20T00:00:00Z'), {provider_version_id:'n1', provider_created_on:'2026-12-05T21:50:50Z'}],
  ]);
  assert.equal(newestRelease(releases).revision, 'new.1');
  assert.equal(newestRelease(releases).time_source, 'provider_created_on');
});

test('a deployment-time record for another version is ignored', () => {
  const [release] = build([['x', rec('x.1', 'v9', 'v8', '2026-12-01T00:00:00Z'), {provider_version_id:'other', provider_created_on:'2027-01-01T00:00:00Z'}]]);
  assert.equal(release.time_source, 'verified_at');
});

test('stale and unpublished revisions fail with a reason; the newest passes', () => {
  const releases = build([['a', rec('r.1', 'v1', 'v0', '2026-12-01T00:00:00Z')], ['b', rec('r.2', 'v2', 'v1', '2026-12-02T00:00:00Z')]]);
  assert.deepEqual(servingVerdict('r.2', releases), {ok:true});
  assert.match(servingVerdict('r.1', releases).reason, /which r\.2 replaced/);
  assert.match(servingVerdict('r.9', releases).reason, /no published release record/);
});

test('this repository: both record filenames are read, and the newest release has no published successor', () => {
  const releases = loadReleases(repo);
  assert(releases.some(r => r.file.endsWith('/deployment.json')), 'reads deployment.json');
  assert(releases.some(r => r.file.endsWith('/deployment-verification.json')), 'reads deployment-verification.json');
  const newest = newestRelease(releases);
  assert(newest, 'a newest release exists');
  assert(!releases.some(r => r.rollback && r.rollback === newest.version), newest.revision + ' was replaced by a published release');
  for (const r of releases) if (r !== newest) assert.equal(servingVerdict(r.revision, releases).ok, false, r.revision + ' would pass as current');
});
