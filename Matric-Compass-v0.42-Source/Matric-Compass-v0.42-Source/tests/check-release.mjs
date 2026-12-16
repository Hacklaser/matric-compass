import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash, createPublicKey, verify } from 'node:crypto';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
const run = promisify(execFile);
const host = 'matric-compass.hacklaser-matric-compass.workers.dev';
const url = new URL(process.argv[2] ?? 'https://' + host);
const minRev = Number(process.argv[3] ?? 9);
assert.equal(url.protocol, 'https:');
assert.ok(url.hostname === host || /^[a-z0-9-]+-matric-compass\.hacklaser-matric-compass\.workers\.dev$/.test(url.hostname));
assert.ok(!url.port && !url.username && !url.password && url.pathname === '/' && !url.search && !url.hash);
assert.ok(Number.isSafeInteger(minRev) && minRev > 0);
const pem = readFileSync(new URL('../catalogue/catalogue-public.pem', import.meta.url));
const key = createPublicKey(pem);
const pinned = key.export({type:'spki', format:'der'}).toString('base64');
const sha = text => createHash('sha256').update(text).digest('base64');
async function get(path) {
  const { stdout } = await run('curl', ['--fail','--silent','--show-error','--compressed','--max-time','15','--proto','=https','--write-out','\n%{http_code}',new URL(path,url).href],{maxBuffer:8*1024*1024});
  assert.ok(stdout.endsWith('\n200'), path + ' did not return HTTP 200');
  return stdout.slice(0,-4);
}
const [html,health,packet] = await Promise.all([get('/'),get('/healthz'),get('/updates.json?client=41')]);
assert.equal(JSON.parse(health).ok,true);
assert.match(html,/<title>Matric Compass<\/title>/);
assert.ok(html.includes(pinned), 'App catalogue public key does not match installed client baseline');
for (const [tag,rule] of [['script','script-src'],['style','style-src']]) {
  const all = [...html.matchAll(new RegExp('<'+tag+'>([\\s\\S]*?)</'+tag+'>','g'))];
  assert.ok(all.length, 'Missing inline ' + tag);
  for (const [,body] of all) assert.ok(html.includes(rule+" 'sha256-"+sha(body)+"'"), 'Invalid CSP hash for '+tag);
}
const env = JSON.parse(packet);
const data = Buffer.from(env.payload,'base64');
assert.ok(verify('sha256', data, key, Buffer.from(env.signature,'base64')), 'Catalogue signature invalid');
const c = JSON.parse(data);
assert.ok(c.schemaVersion===1 && Number.isSafeInteger(c.version) && c.version>=minRev, 'Incompatible or stale catalogue');
assert.ok(c.applicationWindows && !Array.isArray(c.applicationWindows) && Array.isArray(c.funding));
console.log('PASS',url.hostname,'home, inline asset integrity, health, signed catalogue v'+c.version, '('+c.funding.length+' entries)');
