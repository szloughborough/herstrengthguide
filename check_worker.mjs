import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import worker from './worker.mjs';

const urls = [...readFileSync(new URL('./dist/sitemap.xml', import.meta.url), 'utf8').matchAll(/<loc>(.*?)<\/loc>/g)].map(m => m[1]);
let checks = 0;
for (const url of urls) {
  const direct = await worker.fetch(new Request(url));
  assert.equal(direct.status, 200);
  const alias = url + 'index.html?utm_source=audit';
  const response = await worker.fetch(new Request(alias));
  assert.equal(response.status, 301);
  assert.equal(response.headers.get('Location'), url + '?utm_source=audit');
  const www = alias.replace('https://', 'http://www.');
  const combined = await worker.fetch(new Request(www));
  assert.equal(combined.status, 301);
  assert.equal(combined.headers.get('Location'), url + '?utm_source=audit');
  checks += 3;
}
const preview = await worker.fetch(new Request('https://her-strength-guide.szloughborough.workers.dev/'));
assert.equal(preview.headers.get('X-Robots-Tag'), 'noindex, nofollow');
const robots = await worker.fetch(new Request('https://her-strength-guide.szloughborough.workers.dev/robots.txt'));
assert((await robots.text()).includes('Disallow: /'));
assert.equal((await worker.fetch(new Request('https://herstrengthguide.com/no-such-page/'))).status, 404);
const head = await worker.fetch(new Request('https://herstrengthguide.com/', {method: 'HEAD'}));
assert.equal(await head.text(), '');
console.log(JSON.stringify({pages: urls.length, checks: checks + 4, query_preserved: true, preview_noindex: true, missing_status: 404}));
