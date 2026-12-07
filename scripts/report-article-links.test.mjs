import test from 'node:test';
import assert from 'node:assert/strict';
import { articleLinks, addedLinks, probe } from './report-article-links.mjs';

const root = 'https://bitcoinversus.tech/2026/12/07/';
const existing = root + 'old/';
const newer = root + 'new/';
const response = (status, location) => new Response(null, { status, headers: location ? { location } : {} });

test('allows only full canonical article URLs and removes tracking and fragments', () => {
  assert.deepEqual([...articleLinks('[one](' + existing + '?utm_source=chat#top) ' +
    '<a href="https://www.bitcoinversus.tech/2026/12/07/old">same</a> ' +
    'https://bitcoinversus.tech.evil.example/2026/12/07/fake/ ' +
    'https://alerts@bitcoinversus.tech/2026/12/07/credential/ ' +
    'https://bitcoinversus.tech:8443/2026/12/07/port/ /2026/12/07/relative/ ' +
    'https://bitcoinversus.tech/wp-content/uploads/photo.webp')], [existing]);
});

test('existing links do not recur when a paragraph moves or its text changes', () => {
  assert.deepEqual(addedLinks('Read ' + existing, 'Updated copy ' + existing + '?ref=home\n' + newer), [newer]);
});

test('reports 404 and 410 but does not label throttling or faults broken', async () => {
  for (const status of [404, 410]) {
    assert.deepEqual(await probe(newer, async () => response(status)), { kind: 'broken', status });
  }
  for (const status of [403, 429, 503]) {
    assert.equal((await probe(newer, async () => response(status))).kind, 'unverified');
  }
  assert.equal((await probe(newer, async () => { throw Error('network'); })).kind, 'unverified');
});

test('follows same-site redirects and does not request other sites', async () => {
  const seen = [];
  const result = await probe(newer, async url => {
    seen.push(url);
    return url === newer ? response(302, existing) : response(200);
  });
  assert.deepEqual(seen, [newer, existing]);
  assert.equal(result.kind, 'ok');
  let count = 0;
  const external = await probe(newer, async () => {
    count++;
    return response(302, 'https://external.example/elsewhere');
  });
  assert.equal(count, 1);
  assert.equal(external.kind, 'unverified');
});
