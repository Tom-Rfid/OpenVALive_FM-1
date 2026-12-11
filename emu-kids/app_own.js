// OpenVALive FM-1 - the app's own part of the emulator's page (fm1-base web/emu/index.html: attach, message).
// The sound lab's dev sounds: factory sounds changed in the lab (va/tools/sound_lab) played by this emulator without
// a new firmware. They come
// - live from the lab when it is open in this browser on the same site (BroadcastChannel "openvalive-dev-sounds"),
// - or from a file the lab saved (the "Dev sounds" button: load a .json),
// and are kept in this browser (localStorage) to be sent again at the next start. Nothing goes to an FM-1.
const KEY = "openvalive-dev-sounds", CHANNEL = "openvalive-dev-sounds";
let node = null, ready = false, label = null, status = () => {};

function kept() {
  try { return JSON.parse(localStorage.getItem(KEY)) || { sounds: {} }; } catch (_) { return { sounds: {} }; }
}
function keep(set) {
  try { localStorage.setItem(KEY, JSON.stringify(set)); } catch (_) {}
}
function count(set) { return Object.keys(set.sounds || {}).length; }
function show() {
  if (label) label.textContent = "Dev sounds: " + (count(kept()) || "none");
}
// a set of dev sounds ({ format, sounds }): every dev sound (whole: true, the sounds it leaves out go back to the
// factory's) or more of them. Only the sounds that changed go to the emulator: a sound sent loads again where it
// plays, so the others keep playing as they are.
function take(set, whole) {
  if (!set || set.format !== "openvalive-dev-sounds" || typeof set.sounds !== "object") {
    status("Not a dev sounds file (the sound lab's)");
    return;
  }
  const before = kept(), all = { format: set.format, sounds: whole ? {} : { ...before.sounds } }, changed = {};
  for (const [k, s] of Object.entries(set.sounds)) {
    if (s && s.params && Object.keys(s.params).length) all.sounds[k] = s; else delete all.sounds[k];
  }
  for (const k of new Set([...Object.keys(before.sounds), ...Object.keys(all.sounds)])) {
    const a = JSON.stringify((before.sounds[k] || {}).params || {}), b = JSON.stringify((all.sounds[k] || {}).params || {});
    if (a !== b) changed[k] = all.sounds[k] || { params: {} };
  }
  keep(all);
  show();
  if (Object.keys(changed).length) send(changed, false);
  else status("Dev sounds: nothing new");
}
function send(sounds, forget) {
  if (node && ready) node.port.postMessage({ type: "app", dev: { forget: !!forget, sounds } });
}

export function attach(ctx) {
  node = ctx.node;
  status = ctx.status || status;
  const bar = document.querySelector(".bar");
  if (bar) {
    const b = document.createElement("button");
    b.type = "button";
    b.title = "The sound lab's dev sounds: load a file the lab saved (.json)";
    label = b;
    show();
    const file = document.createElement("input");
    file.type = "file";
    file.accept = ".json,application/json";
    file.hidden = true;
    file.onchange = async () => {
      const f = file.files && file.files[0];
      if (f) { try { take(JSON.parse(await f.text()), true); } catch (_) { status("This file is not JSON"); } }
      file.value = "";
    };
    b.onclick = () => file.click();
    const f = document.createElement("button");
    f.type = "button";
    f.textContent = "Forget dev sounds";
    f.title = "Back to the factory sounds";
    f.onclick = () => take({ format: "openvalive-dev-sounds", sounds: {} }, true);
    bar.append(b, f, file);
  }
  if ("BroadcastChannel" in self) {
    new BroadcastChannel(CHANNEL).onmessage = (ev) => take(ev.data, !!(ev.data && ev.data.whole));
  }
}

export function message(m) {
  if (m.devReady !== undefined) {
    ready = m.devReady;
    if (ready && count(kept())) send(kept().sounds, true);
  } else if (m.devApplied !== undefined) {
    status(m.devSounds ? `Dev sounds: ${m.devSounds} changed, ${m.devApplied} line(s) playing one reloaded` : "Dev sounds forgotten");
  }
}
