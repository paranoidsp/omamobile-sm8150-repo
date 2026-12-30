# omamobile-browser-camera

Chromium on Linux lists PipeWire's cameras in the order the system found them, back camera first on the OnePlus 7 and
7T, and ignores `facingMode`, which is how phone pages say which camera they want. A small extension puts the front
camera first and answers `facingMode`; `extension/cameras.js` says how.

It is loaded by a policy file (`/etc/chromium/policies/managed/omamobile-browser-camera.json`) from
`/usr/share/omamobile-browser-camera`, for every profile, so `~/.config/chromium-flags.conf` stays the user's own. Its camera
script only wraps the camera calls in https pages.

Google Meet sends an Android browser to the Play Store, so for `meet.google.com` alone `extension/desktop.js` sends a
desktop's user agent. That needs the permission to change request headers on that one host; nothing else is read or
sent.

Remove the package and Chromium drops the extension. Look: `chrome://extensions`, `chrome://policy`.
Test: `test/all` (node, python, openssl).
