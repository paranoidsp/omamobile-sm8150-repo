// SPDX-License-Identifier: MIT
// Chromium on Linux lists PipeWire's cameras in the order the system found them (the back one first on these phones)
// and ignores `facingMode`, the way phone pages say which camera they want. Here: the front camera comes first, and
// facingMode "user" / "environment" picks the front / back camera. The names are WirePlumber's "Built-in Front Camera"
// and "Built-in Back Camera". A page that names a camera itself (deviceId) gets that one, and without such a camera
// (a USB webcam, a fake device) nothing changes.
(() => {
  'use strict';
  const media = navigator.mediaDevices;
  if (!media || typeof MediaDevices !== 'function') return;
  const FRONT = /\bfront camera\b/i, BACK = /\b(back|rear) camera\b/i;
  const facingOf = label => FRONT.test(label) ? 'user' : BACK.test(label) ? 'environment' : null;
  const enumerate = MediaDevices.prototype.enumerateDevices, getMedia = MediaDevices.prototype.getUserMedia;

  // Only the cameras change places among themselves; microphones and speakers stay where they are.
  async function devices() {
    const list = await enumerate.call(media);
    const cameras = list.filter(d => d.kind === 'videoinput');
    const sorted = [...cameras.filter(d => facingOf(d.label) === 'user'), ...cameras.filter(d => facingOf(d.label) !== 'user')];
    return list.map(d => d.kind === 'videoinput' ? sorted.shift() : d);
  }

  const values = c => c == null ? [] : typeof c === 'string' ? [c] : Array.isArray(c) ? c : values(c.exact ?? c.ideal);

  // The constraints without facingMode, and the side wanted; null when the page chose a camera itself or wants none.
  function split(constraints) {
    const video = constraints?.video;
    if (!video) return null;
    if (video === true) return { side: 'user', video: {} };
    if (typeof video !== 'object' || values(video.deviceId).length || video.mandatory || video.optional) return null;
    const { facingMode, ...rest } = video;
    if (Array.isArray(rest.advanced)) rest.advanced = rest.advanced.map(({ facingMode, ...set }) => set);
    return { side: values(facingMode).includes('environment') ? 'environment' : 'user', video: rest };
  }

  async function getUserMedia(constraints) {
    const want = split(constraints);
    if (!want) return getMedia.call(media, constraints);
    const find = async () => (await enumerate.call(media)).find(d => d.kind === 'videoinput' && facingOf(d.label) === want.side);
    const exact = d => ({ ...constraints, video: { ...want.video, deviceId: { exact: d.deviceId } } });
    const known = await find();
    if (known) return getMedia.call(media, exact(known));
    // Without the permission the cameras have no names yet: ask first, then look again.
    const first = await getMedia.call(media, constraints);
    const side = facingOf(first.getVideoTracks()[0]?.label ?? '');
    if (!side || side === want.side) return first;
    const camera = await find();
    if (!camera) return first;
    first.getTracks().forEach(t => t.stop());
    return getMedia.call(media, exact(camera));
  }

  // What a track says about itself, for pages that switch from one side to the other.
  function describe(name, change) {
    const original = MediaStreamTrack.prototype[name];
    if (!original) return;
    define(MediaStreamTrack.prototype, name, function () {
      const result = original.call(this), side = this.kind === 'video' ? facingOf(this.label) : null;
      return side ? change(result, side) : result;
    });
  }
  const define = (object, name, value) => Object.defineProperty(object, name, { value, writable: true, configurable: true, enumerable: true });

  define(MediaDevices.prototype, 'enumerateDevices', function enumerateDevices() { return devices(); });
  define(MediaDevices.prototype, 'getUserMedia', function (constraints) { return getUserMedia(constraints); });
  describe('getSettings', (s, side) => ({ ...s, facingMode: side }));
  describe('getCapabilities', (c, side) => ({ ...c, facingMode: [side] }));
})();
