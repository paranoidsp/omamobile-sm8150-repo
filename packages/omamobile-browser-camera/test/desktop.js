// SPDX-License-Identifier: MIT
// desktop.js run as the worker and as the page, with a phone's user agent and with a desktop's.
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const dir = __dirname + '/../extension/';
const code = fs.readFileSync(dir + 'desktop.js', 'utf8'), manifest = require(dir + 'manifest.json');
const phone = 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Mobile Safari/537.36';
const laptop = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36';

function run(agent, worker) {
  class Navigator { get userAgent() { return agent; } }
  const got = {};
  const chrome = worker ? { declarativeNetRequest: { updateDynamicRules: r => Object.assign(got, r) } } : undefined;
  const navigator = new Navigator();
  vm.runInNewContext(code, { Navigator, navigator, chrome, Object });
  return { got, navigator };
}

const rule = run(phone, true).got.addRules[0];
assert.strictEqual(rule.action.requestHeaders.find(h => h.header === 'user-agent').value, laptop);
assert.deepStrictEqual([...rule.condition.requestDomains], ['meet.google.com']);
assert.strictEqual(run(phone, false).navigator.userAgent, laptop);
assert.strictEqual(run(laptop, true).got.addRules.length, 0);
assert.strictEqual(run(laptop, false).navigator.userAgent, laptop);
// Only Meet: neither the page script nor the host permission reaches another site.
for (const s of manifest.content_scripts.filter(s => s.js.includes('desktop.js')))
  assert.deepStrictEqual(s.matches, ['https://meet.google.com/*']);
assert.deepStrictEqual(manifest.host_permissions, ['https://meet.google.com/*']);
assert.strictEqual(manifest.background.service_worker, 'desktop.js');
console.log('desktop: ok');
