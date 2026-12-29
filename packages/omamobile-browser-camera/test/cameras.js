#!/usr/bin/env node
// SPDX-License-Identifier: MIT
// extension/cameras.js against a made-up browser with Chromium's behaviour: back camera first, facingMode unknown,
// no names before the permission.
const assert = require('node:assert'), fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, '../extension/cameras.js'), 'utf8');

function browser(cameras, allowed) {
  const calls = [];
  class MediaStreamTrack {
    constructor(kind, label) { this.kind = kind; this.label = label; this.live = true; }
    stop() { this.live = false; }
    getSettings() { return { width: 480 }; }
    getCapabilities() { return { facingMode: [] }; }
  }
  class MediaDevices {
    async enumerateDevices() {
      const all = [['audioinput', 'Default'], ...cameras.map(c => ['videoinput', c]), ['audiooutput', 'Default']];
      return all.map(([kind, label]) => ({ kind, label: allowed ? label : '', deviceId: allowed ? 'id:' + label : '' }));
    }
    async getUserMedia(c) {
      calls.push(JSON.parse(JSON.stringify(c)));
      if (c.video?.facingMode?.exact) throw new Error('OverconstrainedError');
      allowed = true;
      const id = c.video?.deviceId, label = (id?.exact ?? id)?.slice(3) ?? cameras[0];
      const tracks = [...(c.audio ? [new MediaStreamTrack('audio', 'Default')] : []), ...(c.video ? [new MediaStreamTrack('video', label)] : [])];
      return { getTracks: () => tracks, getVideoTracks: () => tracks.filter(t => t.kind === 'video') };
    }
  }
  const mediaDevices = new MediaDevices();
  vm.runInNewContext(source, { navigator: { mediaDevices }, MediaDevices, MediaStreamTrack });
  return { mediaDevices, calls };
}

const BACK = 'Built-in Back Camera', FRONT = 'Built-in Front Camera';
const pick = async (constraints, { cameras = [BACK, FRONT], allowed = true } = {}) => {
  const b = browser(cameras, allowed), stream = await b.mediaDevices.getUserMedia(constraints);
  return { ...b, stream, camera: stream.getVideoTracks()[0]?.label };
};

(async () => {
  const list = await browser([BACK, FRONT], true).mediaDevices.enumerateDevices();
  assert.deepEqual(list.map(d => d.label), ['Default', FRONT, BACK, 'Default']);

  for (const allowed of [true, false]) {
    for (const [video, camera] of [
      [true, FRONT], [{ width: 640 }, FRONT], [{ facingMode: 'user' }, FRONT], [{ facingMode: { exact: 'user' } }, FRONT],
      [{ facingMode: { ideal: ['environment'] } }, BACK], [{ facingMode: 'environment' }, BACK]])
      if (allowed || !video.facingMode?.exact)
        assert.equal((await pick({ video, audio: true }, { allowed })).camera, camera, JSON.stringify([video, allowed]));
  }
  assert.equal((await pick({ video: { facingMode: { exact: 'environment' } } })).camera, BACK);

  // The page's own choice, sound alone, and other cameras: passed on as they are.
  assert.equal((await pick({ video: { deviceId: 'id:' + BACK } })).camera, BACK);
  assert.deepEqual((await pick({ audio: true })).calls, [{ audio: true }]);
  const usb = await pick({ video: { width: 640 } }, { cameras: ['USB Webcam'] });
  assert.equal(usb.camera, 'USB Webcam');
  assert.deepEqual(usb.calls, [{ video: { width: 640 } }]);

  // The page's other wishes stay, and the page learns which side it has.
  const wish = await pick({ audio: true, video: { width: 1280, facingMode: 'user' } });
  assert.deepEqual(wish.calls, [{ audio: true, video: { width: 1280, deviceId: { exact: 'id:' + FRONT } } }]);
  const track = wish.stream.getVideoTracks()[0];
  assert.equal(track.getSettings().facingMode, 'user');
  assert.equal(track.getSettings().width, 480);
  assert.deepEqual([...track.getCapabilities().facingMode], ['user']);
  console.log('cameras: ok');
})().catch(e => { console.error(e); process.exit(1); });
