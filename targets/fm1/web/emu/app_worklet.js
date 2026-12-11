// OpenVALive FM-1 - the app's own part of the emulator's worklet (fm1-base web/emu/worklet.js: globalThis.fm1App).
// The sound lab's dev sounds (web.c, va/app/src/dev_sounds.c): the page sends { type: "app", dev: { forget, sounds } }
// - forget: true forgets every dev sound first
// - sounds: { "<sound number>": { params: { "<parameter id>": value 0..1 } } }, each sound's changes replacing its
//   earlier ones
// and the changed sounds load again where they play. Answers { type: "app", devApplied: lines, devSounds: n }.
globalThis.fm1App = {
  load(fm1) {
    fm1.port.postMessage({ type: "app", devReady: !!fm1.ex.web_dev_sound });
  },
  message(fm1, m) {
    const ex = fm1.ex, d = m && m.dev;
    if (!d || !ex.web_dev_sound) return;
    if (d.forget) ex.web_dev_forget(-1);
    let n = 0;
    for (const [sound, s] of Object.entries(d.sounds || {})) {
      ex.web_dev_forget(+sound);
      for (const [id, v] of Object.entries((s && s.params) || {})) ex.web_dev_sound(+sound, +id, +v);
      n++;
    }
    fm1.port.postMessage({ type: "app", devApplied: ex.web_dev_apply(), devSounds: n });
  },
};
