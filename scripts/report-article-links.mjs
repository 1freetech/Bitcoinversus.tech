import { execFileSync } from 'node:child_process';
import { appendFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const site = 'https://bitcoinversus.tech';
const hosts = new Set(['bitcoinversus.tech', 'www.bitcoinversus.tech']);
const articlePath = /^\/20\d{2}\/(?:0[1-9]|1[0-2])\/(?:0[1-9]|[12]\d|3[01])\/[^/]+\/?$/;
const maxUrls = 60;

export function articleLinks(text) {
  const found = new Set();
  for (const [value] of text.matchAll(/https?:\/\/[^"'<>\s\\\])}]+/gi)) {
    try {
      const url = new URL(value.replace(/[,.!?;:]+$/, ''));
      if (!hosts.has(url.hostname) || url.username || url.password || url.port ||
          !articlePath.test(url.pathname)) continue;
      found.add(site + url.pathname.replace(/\/?$/, '/'));
    } catch { /* malformed URL */ }
  }
  return found;
}

export function addedLinks(before, after) {
  const old = articleLinks(before);
  return [...articleLinks(after)].filter(url => !old.has(url));
}

function articleContent(path, text) {
  if (!path.endsWith('.json') || path === 'src/data/wp-snapshot.json') return text;
  const data = JSON.parse(text);
  const entry = data.wordpress?.post ?? data.wordpress ?? data.post ?? data;
  return typeof entry.content === 'string' ? entry.content : entry.content?.raw ?? '';
}

function git(args) {
  return execFileSync('git', args, { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
}

function changedLinks(base, head) {
  const links = new Map();
  const unread = [];
  const records = git(['diff', '--no-renames', '--name-status', '--diff-filter=AM', '-z',
    base, head, '--', 'archive/', 'archives/', 'editorial/archives/', 'posts/', 'src/data/wp-snapshot.json']).split('\0');
  for (let i = 0; i + 1 < records.length && records[i]; i += 2) {
    const [status, path] = records.slice(i, i + 2);
    if (!/\.(html|md|json)$/i.test(path) || /\.qa\./i.test(path) ||
        /(?:^|\/)(?:drafts?|qa|ledgers?)(?:\/|[-.])/i.test(path)) continue;
    try {
      const before = status === 'A' ? '' : articleContent(path, git(['show', base + ':' + path]));
      const after = articleContent(path, git(['show', head + ':' + path]));
      for (const url of addedLinks(before, after)) {
        if (!links.has(url)) links.set(url, new Set());
        links.get(url).add(path);
      }
    } catch { unread.push(path); }
  }
  return { links, unread };
}

export async function probe(url, request = fetch) {
  const signal = AbortSignal.timeout(6_000);
  for (let i = 0; i <= 4; i++) {
    try {
      const response = await request(url, { redirect: 'manual', signal });
      const status = response.status;
      const location = response.headers.get('location');
      await response.body?.cancel();
      if (status === 404 || status === 410) return { kind: 'broken', status };
      if (status >= 200 && status < 300) return { kind: 'ok', status };
      if (![301, 302, 303, 307, 308].includes(status) || !location || i === 4) {
        return { kind: 'unverified', reason: 'HTTP ' + status };
      }
      const next = new URL(location, url);
      if (next.protocol !== 'https:' || !hosts.has(next.hostname) || next.port ||
          next.username || next.password) return { kind: 'unverified', reason: 'redirect outside BitcoinVersus.tech' };
      next.hash = '';
      next.search = '';
      url = next.href;
    } catch { return { kind: 'unverified', reason: 'request failed or timed out' }; }
  }
}

const display = value => String(value).replace(/[\x00-\x1f\x7f<>]/g, ' ').replace(/\x60/g, "'");

async function main() {
  const [base, head] = process.argv.slice(2);
  if (![base, head].every(ref => /^[0-9a-f]{40}$/i.test(ref ?? '')) || /^0+$/.test(base)) {
    console.log('BitcoinVersus link report skipped: no valid commit range.');
    return;
  }
  const { links, unread } = changedLinks(base, head);
  const selected = [...links].slice(0, maxUrls);
  const results = [];
  for (let i = 0; i < selected.length; i += 3) {
    results.push(...await Promise.all(selected.slice(i, i + 3).map(async ([url, files]) =>
      ({ url, files, ...await probe(url) }))));
  }
  const broken = results.filter(x => x.kind === 'broken');
  const uncertain = results.filter(x => x.kind === 'unverified');
  const lines = [
    '### BitcoinVersus article links',
    '',
    'Checked ' + results.length + ' of ' + links.size + ' newly added URLs. ' +
      broken.length + ' returned 404/410; ' + uncertain.length + ' could not be verified.',
  ];
  if (links.size > maxUrls) lines.push('Remaining URLs were not checked (60-link limit per run).');
  if (unread.length) lines.push(unread.length + ' changed files could not be read or parsed.');
  if (broken.length) lines.push('', '**Broken links:**', ...broken.map(x => '- HTTP ' + x.status +
    ': ' + x.url + ' (added in ' + [...x.files].slice(0, 3).map(display).join(', ') + ')'));
  if (uncertain.length) lines.push('', '**Inconclusive:**', ...uncertain.map(x => '- ' + x.url + ': ' + x.reason));
  const summary = lines.join('\n') + '\n';
  console.log(summary);
  if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, summary);
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) await main();
