// SPDX-License-Identifier: MIT
// Google Meet sends an Android browser to the Play Store, so Meet alone gets a desktop's user agent. This file is both
// the service worker (rewrites the request header) and the page script on meet.google.com (rewrites navigator).
// Every other site still sees the phone.
(() => {
  'use strict';
  const HOST = 'meet.google.com';
  const desktop = ua => /\(Linux; Android[^)]*\)/.test(ua)
    ? ua.replace(/\(Linux; Android[^)]*\)/, '(X11; Linux x86_64)').replace(' Mobile Safari/', ' Safari/') : null;
  const ua = desktop(navigator.userAgent);
  const rules = globalThis.chrome?.declarativeNetRequest;
  if (!rules) { // the page
    if (!ua) return;
    for (const [name, value] of [['userAgent', ua], ['appVersion', ua.replace(/^Mozilla\//, '')], ['platform', 'Linux x86_64']])
      Object.defineProperty(Navigator.prototype, name, { get: () => value, configurable: true });
    return;
  }
  const header = (name, value) => ({ header: name, operation: 'set', value });
  rules.updateDynamicRules({
    removeRuleIds: [1],
    addRules: ua ? [{
      id: 1,
      action: { type: 'modifyHeaders', requestHeaders: [
        header('user-agent', ua), header('sec-ch-ua-mobile', '?0'), header('sec-ch-ua-platform', '"Linux"')] },
      condition: { requestDomains: [HOST], resourceTypes: ['main_frame', 'sub_frame', 'xmlhttprequest', 'script', 'other'] },
    }] : [],
  });
})();
