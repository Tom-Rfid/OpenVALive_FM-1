# Changelog

# v0.3.7 — 20 December 2026 (OpenVALive CORE v0.4.7; 0.3.5 and 0.3.6 were previews only)

- KEYS ON SCREEN on by default (a layer button held shows what its keys do; OPTION CONTROL turns it off).
- BEAT GRID remade (6 rows of families, a cursor, steps cut in 2-4, velocity) and the NOTE GRID for synth tracks (FX in
  STEP REC: three octaves in colours) (CORE).
- The electro sound families back in their order (CORE).

- A plays the drum kits too; BOING DRUM, TAIKO, POP DRUM in the electro firmware (CORE).
- MOVE, a knob page (FX + white key 8): TREMOLO, GATE, PSY SWEEP, PHASER, FLANGER on the tempo, each synth line its own (CORE).
- HOME: FADE IN, FADE OUT (8 bars, then STOP), RISER 4 / 8 bars (CORE).
- LOOP EDIT: FX goes through NOTE, FINE (by the 32nd), BAR (COPY, QUANTIZE); UNDO / REDO and the mutes (SEL held)
  without leaving; the mutes back on leaving (CORE).

- FX held on A to every line; DIST K4 = the line's LEVEL; knob steps on round values; DIST after USER (CORE).
- LIMITER and SPEAKER BASS in OPTION CONTROL (the built-in speaker: a 130 Hz low cut with virtual bass, so kicks no
  longer saturate it; nothing changes with the jack).
- The battery: a bar under the header's line (no icon nor figure), pale yellow dashes running out when plugged in (CORE).
- Sound families: pianos, bass, drums first (CORE).

# v0.3.4 — 12 December 2026 (OpenVALive CORE v0.4.4)

- Kids: the DRUMS family on the keyboard, with three cartoon drums, BOING DRUM, TAIKO and POP DRUM, and TALKING DRUM
  (CORE).

# v0.3.3 — 12 December 2026 (OpenVALive CORE v0.4.3)

- Kids: PIANO, FM PIANO (an 80s FM electric piano) and LEAD; a failed automatic save waits longer each time (CORE).

# v0.3.2 — 11 December 2026 (OpenVALive CORE v0.4.2)

- Drums, every key of every kit checked: the four toms tuned up with a stick on the skin, at the snares' level; the
  second snare (E) its own sound, higher and drier; PIGGY's and LOFI's hats heard; the kicks no longer saturate, with
  more punch (a faster pitch drop, a louder click).

# v0.3.1 — 11 December 2026 (OpenVALive CORE v0.4.1)

- The **sound lab** (https://tom-rfid.github.io/OpenVALive_CORE/lab/): every sound of the firmware in the browser, every
  parameter live; its changes play in this emulator (and the kids one, /emu-kids/).
- BOOM: its pitch drop heard (it sounded like DEEP SUB); 909, PSY and IRON kits less driven (no more crushed cymbals).
- The browser emulator plays the **dev sounds** of CORE's sound lab (`va/tools/sound_lab`): factory sounds changed in
  the lab, without a new firmware, live from the lab or from its `.json` (the **Dev sounds** button). Emulator only
  (`web_cflags = ["-DOLS_DEV_SOUNDS"]`, `targets/fm1/web.c`, `targets/fm1/web/emu/`): nothing in the firmware.

- Ten new sounds (PSY PLUCK, ACID 303 DIST, ROLLING BASS, TALKING DRUM, SUPERSAW, SHIMMER PAD, TAPE PAD, AAH PAD, PSY FX,
  SPACE DRONE); TRIBAL round and fat; the drum kits punchier (kick, then snare, clap and hats brought up) and retuned
  apart (808, 909, TIGHT, 606, PSY).

- Kids: the sounds that were a short beep (TRIBAL, OINK, BUBBLES, BIRD, DUCK, XYLO, HANDCLAP, ZIP, SPLASH) or cut short
  (TOY PIANO, MEOW, FROG, BOING, SPARKLE, JINGLE) now last 0.15 .. 0.9 s, even tapped.

- **STEP REC** (REC at STOP on a track): a note or a chord a step on a synth track (SEL / NOTE: rest, or tie with a key
  held; EDIT: a step back), the **BEAT GRID** on a drum track (16 steps on the white keys, SELECT the instrument,
  OCT- / OCT+ the bar). One UNDO for it all. LOOP REC, GRAB, PUNCH and overdub unchanged.
- **Metronome** on HOME + the 4th white key (on release).
- **LOOP EDIT**: PLAY from STOP plays this loop alone; a red playhead.
- Sounds: on an empty or muted track a sound changes at once, without the check mark (kept for SEL taking a waiting
  sound). Settings format OLSJ (OLSI's are read).
- **Battery** at the top right of the header (level, %; provisional until measured: OPTION CONTROL shows the reading).

# v0.3.0 — 7 December 2026 (OpenVALive CORE v0.4.0)

## 7 December 2026 — 0.3.0: the live release

What the 0.2.x previews of the motion branch brought, tried on the keyboards.

- **Recording**: LOOP REC from bar line to bar line (EDIT tapped, 1 to 12 bars, examples in the guide), GRAB (EDIT
  held: the phrase just played becomes the loop), PUNCH (REC held + keys), overdub (REC tapped). The first loop sets
  the empty tracks; a loop's "1" is at the left of its line wherever it was started; QUANT keeps slides and fast notes.
- **Motion lanes**: ARP or REC held + K1..K4 records that knob's movement, four lanes a track (MOTION K1..K4 in OPTION
  CONTROL).
- **Layers rearranged**: FX + keys 1–7 go straight to the knob pages; SEL has MUTE OTHERS, ROTATE / REVERSE and
  UNMUTE ON BAR / LOOP; ARP the creative gestures; HOME the quick settings (CLOCK, FULL MIDI, drum keys).
- **Sound**: DELAY SYNC (note lengths at the tempo), a master REVERB (ROOM / HALL), Morph that leaves the mutes alone.
- **Never lost**: the live set saves itself when stopped (SAVE ALL still there); an empty scene says so.
- **Kids**: its own firmware (logo, sounds, MAX VOLUME), in the release v0.3.0-kids.

## 6 December 2026 — 0.2.10: Morph leaves the mutes alone, TEMPO keeps the header's right

- MORPH (knob or wheel) no longer brings muted tracks back; a scene recall and XFADE still take the scene's mutes.
- Turning the tempo: TEMPO on the left, MASTER, CPU, the transport and the BPM (bright, bold) stay on the right.

## 6 December 2026 — 0.2.9: UNMUTE ON BAR / LOOP

- SEL + the 2nd black key: an unmute while playing waits for the next bar (BAR) or for the start of the track's own
  loop (LP); kept with the settings. The waiting track's number and notes blink fast.

## 6 December 2026 — 0.2.8: FX page shortcuts, SEL / ARP / HOME rearranged

- FX + keys 1–7: the knob pages at once; FX RESET on the 3rd black key, PAN (SMK-37) on the 1st.
- SEL: MO (MUTE OTHERS), ROTATE < / >, REVERSE, EUCLID on keys 11–16. ARP: the other creative gestures on keys 1–12.
- HOME: CLOCK IN / OUT, FULL MIDI, DRUMS ORIGINAL / GM on the right.
- An unmute waiting for its bar blinks fast (keys, screen keyboard, SMK-37 pads).

## 6 December 2026 — 0.2.7: the live set kept by itself, clearer layer names (branch motion, CORE e33dd5b)

- The live set is saved by itself: stopped, 3 s after the last change (SAVE ALL still there; not after a SAFE START).
- GLO + an empty scene: "SCENE n EMPTY" in red, nothing done.
- On-screen key names: MUTE across SEL's keys 1–4, LOAD / SAVE across the scenes' and USER sounds' keys; SAVE's
  title "T1 SAVE SOUND"; let go to take it: an arrow up and a push button.

## 6 December 2026 — 0.2.6: a loop's "1" at the left, QUANT for slides, perform loops (branch motion, CORE 7f1482a)

- A LOOP REC take or a GRAB started on any bar: its first bar is the loop's start, at the left of the track line (the
  notes at the left showed nowhere when the loop came round). While a take records, the old notes dim and the take's
  notes show bright where they are played. LOOP EDIT's playhead from the loop's "1".
- QUANT: a slide across the keys keeps its rhythm, a fast double stays two notes, no same-pitch overlap.
- Perform loops divide the running loop again (same start) and let go on the next 1/16; a muted track comes back
  with its loop.

## 5 December 2026 — DELAY SYNC, master reverb, unmutes on the bar (branch motion, CORE 03dac69)

- OPTION CONTROL: DELAY TIME SYNC / FREE, REVERB (OFF..100 %), REVERB SIZE (ROOM / HALL); a track unmuted while
  playing comes back on the next bar.

## 4 December 2026 — motion lanes v2 (branch motion, CORE 9f91b89)

- ARP or REC held + K1..K4, the loop playing: that knob's motion lane (MOTION K1..K4 in OPTION CONTROL); the track's
  line shows it (cyan playing, violet stopped). CREATIVE FORCE in OPTION CONTROL (was ARP + K1).

## 4 December 2026 — LOOP REC bar line to bar line, GRAB on EDIT held (CORE 2afc8d3)

- **EDIT tapped**: LOOP REC from the bar line nearest the press to the bar line nearest EDIT again, 1..12 bars
  ("3/4 BARS" / "4 BARS" on the line). The elastic take and FREE LOOP are gone.
- **EDIT held 0.4 s: GRAB**, the phrase just played becomes the loop.
- Tests: capture.txt rewritten (start / end on the bar lines, a menu button, no note, GRAB), loop.txt (5 bars, 12
  bars by itself) in place of elastic.txt.

## 4 December 2026 — PUNCH on REC held (CORE d49cd16)

- **REC held + keys** (any key): PUNCH until REC is let go. REC + the leftmost key (RESET) is gone: SEL's CLEAR TRACK.
  EDIT held no longer punches.

## 3 December 2026 — CORE b057b65: FREE LOOP, "HOLD = PUNCH"

- EDIT (GLOBE on the SMK-37) tapped twice within 0.4 s: FREE LOOP, its own length in whole bars from the first note
  to EDIT (1 to 12), yellow on the line; the track's next reference. Held without a note: "HOLD = PUNCH" in orange.
## 3 December 2026 — dev-kids: themes; va: CORE dev-kids 068aeaf

- **A firmware per theme** (OpenVALive CORE `profiles/`): electro as before, and **kids** (`openvalive-fm1-kids-X.fwsc`, `OpenVALive-FM1-Kids-X.zip`):
  its 54 sounds in 8 families (20 of its own, synthesised), its toy-block boot picture, MAX VOLUME 70 % and SCALE LOCK
  PENTA at start. Built by `sh scripts/profile.sh kids && python3 ~/fm1-base/tools/build.py targets/fm1-kids`; CI builds both.
- OPTION CONTROL: **MAX VOLUME** (the MASTER's ceiling) and **SCALE LOCK** (OFF / MAJOR / MINOR / PENTA / PENTA MIN /
  BLUES), for every theme. Doc 21 = CORE's doc 19.
- Tests: the kids build in the simulator (`targets/fm1/tests/kids.txt`: its sounds at start, limits, the scale on three keys); menus: SCALE LOCK.

## 3 December 2026 — dev-sons: dev merged in; va: CORE 54a25e3 (sounds.conf, fixed sound numbers, settings OLSI)

- The sounds' numbers are fixed for good (drum kits from 96, USER from 112): the simulator scripts follow. Settings
  "OLSI" read the OLSH of the dev-sons previews and every older format. dev-sounds is dropped: its settings go back to
  the defaults. The sounds a firmware builds, their order and families: CORE's `sounds.conf`.

## 3 December 2026 — CORE 5204735: LOOP REC, an elastic take (4 → 8 → 12 bars)

- The take keeps the track's own length and grows by it when played past the point it started from (an 8th after
  it: the phrase's end on the "1"); silent there, it plays itself back, a note reopens it, a round untouched ends it.
  The line orange while it grows, its bars on the right. Loops up to 12 bars.

## 3 December 2026 — CORE 4264873: LOOP REC and the punch, the track's old loop goes quiet

- From EDIT (GLOBE on the SMK-37) pressed to the take's end, the selected track's old loop is silent: only the keys
  and the take sound, the other tracks play on. Another line selected ends the take on its own track.

## 1 December 2026 — QUANTIZE AUTO and its force, in OPTION CONTROL (CORE 1497892; tried on the keyboard 2 Dec: it works)

- When a take ends, its first note goes on the 16th with the whole take, then each note QUANT FORCE % of the way to
  its grid line (60 % by default); triplets and pushed notes stay, a flam moves as one; AUTO (default) puts rolls on
  the 32nd or the 16th triplet. QUANTIZE (OFF / 1/16 / AUTO) and QUANT FORCE are OPTION CONTROL rows, kept with the
  settings; SETUP's K3 and SEL's 7th white key (QNT) are free. Docs: the user guide's "Quantize" section, doc 21, 22.

## 1 December 2026 — branch dev-sons (on dev-tribal, with evo)

- CORE dev-sons: 13 new synth sounds (PWM PAD, SYNTH BASS, FAT MONO, FOREST BASS, AIRPORT PAD, BREATH, OB BRASS,
  HARP, GLASS, DUNGEON, MUSIC BOX, ACID FOLD, LIVING PAD), kits DRUMS 606 and DRUMS PSY: 81 factory sounds; settings
  OLSH (0.1.x's and dev-tribal's migrate); the level classes (CORE tools/levels, doc 23).
- Docs: 20 (the 81 sounds, in order, TRIBAL and the 15 new), 05, README, MANUAL; the simulator scripts: the drum kits
  from 74, the USER sounds from 81.

## 1 December 2026 — branch evo (preview, not released): CORE evo

- OpenVALive CORE evo: the **DIST** page (MODE TUBE / HARD / FOLD, DRIVE, CRUSH, VOLUME), **motion lanes** (ARP held +
  K2), the creative **FORCE** (ARP held + K1), CLOCK IN / OUT kept by SAVE ALL and the clock sent while stopped
  (CORE's CHANGELOG).
- Simulator: `menus.txt` (8 pages, DIST, the new sound's page), `basic.txt` (FORCE, CLOCK OUT after a reboot),
  `motion.txt` (new); 258 checks.
- Docs: 05, 21 (the creative layer in detail, DIST, the clock), 22 (MCL, the DIST screen, keys-arp.png).

# v0.1.1 — 27 November 2026

- `fmhub.json`: the SMK-37 card (`smk37`: what, image docs/img/smk37-card.png, install, guide). The firmware is 0.1.0's.

## 26 November 2026 — CORE 8416fe9: MOOD per track, FX held aligns the tracks, a taken sound in green, BLEEP / METAL levels

- MACRO renamed MOOD, each track its own; USER's knobs on the selected track keep a value per track; FX held + a knob:
  the other tracks come to its value in five detents (mint bars); a sound taken: the title green with a check mark.
- BLEEP 20 % louder, METAL 10 % softer. (CORE's CHANGELOG has the details.)

## 20 November 2026 — the sounds levelled by measure; the slicer on a track; SEL and SEQ rearranged

- Every synth sound levelled by measure (`tools/level_sounds.py`: a K-weighted level, each note by its loudest 100 ms,
  to the median, 3 dB of headroom at the peak): 50 of 59 within 0.1 dB; it replaces the levels set by ear today.
- SLICER: the selected track only (on A, the whole mix as before); OCT- / OCT+ while it runs: 1/4 … 1/64.
- SEL layer: A VOL on the 6th white key, CLEAR TRACK on the 4th black key (red name), LOOP EDIT on the 3rd black key
  (at once). SEL + SELECT: "SWAP TRACK" / "SELECT LINE" in the title; OCT- / OCT+ give it up.
- SEQ layer in groups: the loops, SLICER, DELAY (time), FILTER shut / open, DRIVE, CRUSH, the cuts, OFF; the names
  coloured by group. FX: the drum keys ORIGINAL / GM on the 6th / 7th white keys.
- SEQ lit with FX and SEL; SAVE no longer lit for something to save (its SAVE ALL key blinks).
- The C lines on the screen keyboard 2 pixels wide.
- A setting kept at once (HELP AT START...) is written with the sound paused and tried again if the flash refuses.
- SAVE can go in one step behind a fade (APP_SAVE_ONE_GO, the SMK-37).

## 20 November 2026 — bigger key names on the screen keyboard

- The keys' names on the screen keyboard in a 5x7 font (was 3x5): easier to read. The black keys are 20 % shorter
  from the bottom, so the white keys' names sit under them.

## 20 November 2026 — LOAD USER takes the sound at once

- SAVE + white key 1–8 (LOAD USER) puts the sound on the line at once, also while its loop plays (it waited for SEL,
  as a sound turned on PRESET does).

## 20 November 2026 — sound levels evened out

- Louder: DEEP SUB, ARP and DUB CHORD by 20 %; RUBBER, PLUCK, POLY, VINTAGE KEYS, LUTE and the whole F7 family (PAD,
  STRINGS, DEEP PAD, STRINGS 70, CHOIR, SWEEP, FLUTE, WHALE) by 10 %.
- Softer: PSY BASS by 20 %; the whole F9 family (DRONE, RUMBLE, WIND, HOLD, CREAK, GRUNGE, SCREECH) by 5 %.

## 20 November 2026 — the package named openvalive-fm1

- The release's firmware package is openvalive-fm1-X.Y.Z.fwsc (it was openvalive-X.Y.Z.fwsc): the machine is in its
  name, as the SMK-37's. The rescue (recovery/) tells the unit from the file's name.

## 20 November 2026 — the help pages go by themselves; GOA LEAD and METAL 10 % lower

- The help pages go by themselves after three rounds (six pages, 18 s).
- GOA LEAD and METAL 10 % lower.

## 20 November 2026 — nine new families; SEL on the help pages turns them off

- The 65 sounds in nine families, the most played first in each: ACID, BASS, DRUMS, PERC (short tones), LEAD, KEYS
  (stabs, chords, keys), SOFT, FX, DARK (drones and the harsh ones); USER last. The sounds' numbers in saves are kept.
- On the help pages SEL (NOTE on the SMK-37) turns HELP AT START off for good ("SEL: NO HELP AT START"), and that
  press does nothing else (no tracks layer); another button closes them.

## 20 November 2026 — LOOP REC on EDIT, SAVE on A, sounds

- EDIT tapped while playing arms a loop take: the first note starts it (the line paints green), EDIT again or a menu
  button ends it, and everything played since the first note becomes the loop, to the end of the take (Live Core:
  LIVE_CAPTURE_ARM, LIVE_CAPTURE b = 1). EDIT held + notes is still the punch, over what was there.
- SAVE + SU1–SU8 on A keeps A's own sound (it took the last track's).
- CLICK, DROPS and BLIP longer and louder, DUB CHORD as loud as the other chords, RAVE SAX brassier (two saws, the
  filter blown open on the attack, the pitch scooping up, drive).

## 20 November 2026 — help page KEY COLOURS redrawn; doc 22 and the README at a glance

- KEY COLOURS shows do ré mi (do# ré# neutral) in each colour; pink reads ON RELEASE, LET GO BTN MENU FIRST, THEN KEY,
  with green arrows up.
- Doc 22 (EN / FR): the key colours, the help pages, every layer with its keys' names, the buttons, the set-up
  menus and the sound families, with the firmware's screens; the README shows it at a glance.

## 20 November 2026 — help pages at start

- After the logo, two help pages in turn every 3 s: KEY COLOURS (blue set-up screens, pink on release, mint ready)
  and IN PLAY (EDIT: push FULL LOOP AT END, hold PART LIVE LOOP; REC: LIVE OVERDUB, adds notes on top). Notes and
  SEL (NOTE on the SMK-37) leave them up; any other button or a knob closes them and does its job. A logo cut short
  skips them. OPTION CONTROL: HELP AT START ON / OFF (in a byte that was padding: the settings format stays OLSF).

## 20 November 2026 — key names on the screen keyboard

- The screen keyboard writes each key's name, 3 characters at most, stacked down the key in a 3x5 font (white keys
  at the bottom, every name starting on the same line; black keys at the top). Some names are coloured: E3–E5 and
  SV1–SV8 yellow, STP / FX's RST / T-1 / O- red, HOME's RST / T+1 / O+ green. A dark orange line marks each C.
- SAVE ALL moves to the 6th black key (F#4), between LOAD 8 and SAVE 1.

## 20 November 2026 — WORLD family, RAVE SAX, LUTE, FLUTE, BAGPIPE, DROPS (65 sounds)

- New family **WORLD** (instruments in the module's electro / underground style): RAVE SAX, LUTE, FLUTE, BAGPIPE.
  DROPS (water drops) joins MINIMAL. Nine factory families F1–F9, then USER shown as "US".
- Settings OLSF: the drum kits and USER sounds 5 higher, OLSE / OLSD moved (hidden sounds, USER origins too).

## 20 November 2026 — USER sounds named after their origin

- A USER sound shows the factory sound it was made from: "U3 ACID 303" (in place of "F9 USER 3"); one kept before
  shows "U3 -- NA --". Settings OLSE (OLSD moved, the origins unknown).

## 20 November 2026 — SLICER, LOOP 1/32 by OCT+, effects at once

- PERFORM key 6 is the **SLICER** (the whole mix cut in 1/16s on the beat, smoothed edges). LOOP 1/32 has no key:
  OCT+ from LOOP 1/16 reaches it, OCT- comes back.
- On a track, only the loops are valid on release (SEQ let go first); the effects and breaks (SLICER, filters, delay,
  DRIVE, CRUSH, BREAK, SOLO...) act at once: hold = while held, tap = latched.

## 20 November 2026 — 12 new sounds (60), families by style and dynamics

- New: PLATE (struck metal sheet), DUB CHORD, DEEP STAB, DEEP PAD, RUMBLE (deep, dub, underground), BOOM (808-style
  bass), RUBBER, BLEEP, CLICK (minimal), SQUELCH (between acid and techno), GOA LEAD, HOOVER (psytrance, rave).
- Families: ACID, BASSES, DRUMS, PUNCH (leads, stabs, keys: GOA LEAD, HOOVER, ARP join), MINIMAL (RUBBER, BLEEP,
  CLICK, BLIP, METAL), UNDER (deep, dub, underground), SFX (ZAP and LASER join the transitions), SOFT, USER.
- Settings OLSD: the drum kits and USER sounds 12 higher, older settings moved (hidden sounds too).

## 20 November 2026 — CAPTURE only on an empty track, METAL rings

- CAPTURE's green line (EDIT blinking fast) starts only on a track without a loop: after a REC take, the next note
  no longer starts it. Simulator script capture.txt.
- METAL rings on while held and after (longer decay and release, a little chorus and echo).

## 20 November 2026 — STAB, PLUCK, RISER

- STAB and PLUCK hold with the keys (a body after the attack, a longer release) instead of a 200 ms blip; RISER is
  heard at once (shorter attack, the filter a little open).

## 20 November 2026 — CAPTURE shows what it takes; clips in less RAM

- Playing on the selected track (not recording), from the first note the line paints green as the playhead goes (what
  CAPTURE would take: you see when the loop comes round), the red infinity sign shows and EDIT blinks fast; CAPTURE
  (EDIT tapped) puts the line back at once. A stop, REC or another line ends it too.
- Clips keep their notes in one pool (160 notes for the 14): 3 KB of RAM less.

## 20 November 2026 — REC + key 1: RESET

- REC is a layer too: REC + the leftmost white key, REC let go first, RESETs (clears) the selected track's loop (ENV
  undoes it). REC alone now acts on release.

## 20 November 2026 — families: PSY BASS with the basses, PSY before USER

- PSY BASS joins the basses (F2) and holds as long as the key. The psy hits (ZAP, LASER, BLIP, METAL, ARP) go to F8,
  just before USER: ACID, BASSES, DRUMS, PUNCH, SFX, UNDER, SOFT, PSY, USER.

## 20 November 2026 — no breathing

- Lights and the screen keyboard: offered but not on = dim (steady), on = lit, a few blink fast (MUTE ALL...);
  nothing breathes any more (keys, buttons, A VOL).

## 20 November 2026 — boot screen, hints, HOME set-up keys, sounds

- Fixed: on the FM-1 a key played at power-on did not end the boot screen (keys read between frames).
- "REC (arrow down) PLAY FIRST": green, 1.6 s. A layer button held, its title gone: the header stays empty.
- Stopped: the tracks' notes mint. CAPTURE: "LOOP CAPTURED T1" in green, the line cyan a moment.
- The red infinity sign shows while EDIT is held playing (a loop being made), in place of PLAY.
- HOME: OPTIONS on white key 7, SOUNDS on 8, LOOP EDIT on the 4th black key.
- SOUNDS screen: the families' names stay on their lines, the chosen sound's name on top.
- SCREECH 20 % lower; PSY BASS redone (two saws, strong sub, driven, a little sustain).

## 20 November 2026 — scroll bars, NEXT PAGE

- MAP CONTROL, OPTION CONTROL and SOUND EDIT show a scroll bar on the right when their list is longer than the screen.
- The menus' last line is "→ NEXT PAGE" (was MENU); on it, the help says "<- PRESET ->".

## 20 November 2026 — SAVE ALL is a key

- SAVE alone saves nothing any more: SAVE + the 1st black key = **SAVE ALL** (blinking when something is to be
  saved). Every SAVE-layer key is valid on release (SAVE let go first): LOAD USER 1–8, SAVE USER 1–8, SAVE ALL.
- On a screen keyboard: LOAD keys violet when they hold a sound, grey when empty.

## 20 November 2026 — SAVE in steps, lights by meaning

As OpenVALive CORE: SAVE without the long freeze (in steps, only what changed), SAVE not lit by a mute, FX / SEL lit,
ARP / SEQ / GLO breathing over 2 s, EDIT lit while playing, A VOL valid on release. Simulator scripts updated.

## 20 November 2026 — LOAD / SAVE keys

- SAVE + white keys 1–8 **LOAD** USER 1–8 on the selected line, 9–16 **SAVE** (was 1–8); GLO: titles LOAD / SAVE.
- Screen keyboard (KEYS ON SCREEN): held keys yellow, muted tracks red, SAVE keys pink. Simulator script updated.

## 20 November 2026 — boot screen, PERFORM's title

- Fixed: a key pressed right at power-on played but the boot logo stayed; any key or button now ends it.
- SEQ (PERFORM) held: the title is "∞ DIV / FILTER".
- OPTION CONTROL: **PLAY MODE** LIVE (default) / FULL MIDI. Doc 21: the FM-1 ↔ SMK-37 controls side by side.

## 20 November 2026 — brighter glow, breathing keys

- `APP_DIM_LEVELS`: the dim lights 2.5× brighter; under a layer button the keys it offers breathe over a second.

## 20 November 2026 — HOME keys 8–10, titles, REC / CAPTURE while playing

- HOME + white keys 8 / 9 / 10: SOUNDS, LOOP EDIT, OPTIONS; titles: green check when taken, red when given up,
  gone when another key is pressed; REC and CAPTURE need PLAY; OCT -/+ in SOUNDS.

## 19 November 2026 — SEL valid on release, lights, drum levels

- SEL + white keys 6–16 valid on release; muted tracks blink fast, MUTE ALL lit; SEL blinks while a sound waits;
  infinity sign in place of PLAY while loops play; kick +10 %, D# keys −10 %, G# keys −20 %.

## 19 November 2026 — LOOP EDIT chords, UNDER

- LOOP EDIT: EDIT held + keys = a chord on the note. F7 renamed UNDER. The recording's infinity sign appears with
  the pink line, left of REC.

## 19 November 2026 — 12 new sounds, families by character

- Psytrance and transitions: TALK, PSY BASS, ZAP, LASER, BLIP, METAL, ARP, CHOIR, NOISE, RISER, DOWNLIFTER,
  SHAKER. Families: ACID, PSY, BASSES, DRUMS, PUNCH, SFX, DARK, SOFT, USER.

## 19 November 2026 — recording's pink from the first note

- The pink line starts at the first note recorded (or the punch), to see where the take began and when to stop.

## 19 November 2026 — lights checked, PAN

- Every layer's key lights checked; SAVE held lights the USER slots; the set-up screens light their buttons; SOUND
  EDIT and LOOP EDIT close with any menu button. MAP CONTROL target PAN: stereo on a knob.

## 19 November 2026 — new sounds, MAP CONTROL, OPTION CONTROL, EQ page

- THUNDER, RAIN, CREAK, STRINGS 70, VINTAGE KEYS; nine families (KEYS and SFX added, USER last).
- MAP CONTROL (GLO + SEL): the pages' order, hide a page, the knobs of MACRO, LIVE, EQ and USER; EDIT = default.
- OPTION CONTROL (HOME + key 16): PERC 1–4 (each D# / G# drum key its own sound, new bells and triangle), the page
  a new sound brings per track.
- EQ page: BASS, MID, TREBLE, MID FREQ on the whole mix.
- Playhead green on a red / pink line; a LOOP left on another track is let go by SEQ tapped. Tests: menus.txt,
  loopstop.txt.

## 19 November 2026 — A VOL, MUTE ALL moved

- SEL + first black key (F#3): MUTE ALL, blinking fast while all are out (white key 5 is free now).
- SEL + fourth black key (C#4): **A VOL**, the levels brought together over the longest loop, then it stops.
- SOUNDS: "3/5" under the family names. Test plan: tested on the latest FM-1 revision (no logo under the screen).

## 19 November 2026 — SOUNDS and SETTINGS tidied

- SOUNDS: place / family / ON-HIDDEN under the title, family names in colour, coloured help (SEL ON/OFF, OCT +/-,
  arrow down MENU: OUT). SETTINGS: DRUM KEYS drawn as the two keys (violet = in use; FX + key 15 / 16 still switch
  it live), KEYS ON SCREEN ON green / OFF red.

## 19 November 2026 — SOUNDS: one line a family

- SOUNDS stays open with HOME let go; one line a family (green all offered, blue “F2” some, red line none), a bottom
  MENU line to switch to SETTINGS (PRESET or OCT), any menu button closes and saves. SETTINGS has the MENU line too.

## 19 November 2026 — SOUNDS (favourites)

- HOME + key 14: **SOUNDS**, the sounds PRESET offers, family by family (green offered, red hidden; OCT− / OCT+ the
  whole family). PRESET and the family jumps skip what is hidden and the families left empty. The set-up keys blink
  slowly while HOME is held.
## 19 November 2026 — STAB, POLY, DRUM EQ

- Two sounds: **STAB** (house / techno chord stab, with the leads and keys) and **POLY** (warm Juno-style chords,
  with the pads). 31 sounds; the drum kits and USER sounds 2 higher (settings OLS9, older ones moved by themselves).
- **DRUM EQ** page (red), on a drum track only: BASS, TREBLE, the kick's and the hats' levels.
## 19 November 2026 — titles held, ARP %, recording shown, drums louder; recovery scripts

- A layer button held keeps its title; gestures show ↑ and the button; ARP shows the % a key gives, a tap chooses
  it, ARP let go takes it. Recording: a red infinity sign, the recorded line pink. MORPH unused: red. BARS on A fixed.
- Drums +30 %; clap, cowbell and triangle −20 %.
- `recovery/`: bring back a unit that no longer boots (JieLi USB key from a Raspberry Pi, then M-Flasher).
## 18 November 2026 — sound families

- F1–F7 before the sound's name; PRESET then OCT− / OCT+ jumps families.
## 18 November 2026 — 7 new sounds, LOOP EDIT (va: see VA)

- ACID SQUARE, ACID SCREAM, ACID DEEP, REESE, WOBBLE, DEEP SUB, DUB SIREN (doc 20 updated).
- LOOP EDIT: HOME + white key 15.
## 18 November 2026 — drum maps, settings rows (va: OpenVALive CORE a50da80)

Drum keys: ORIGINAL (toms high to low, D# / G# chosen) or GM map, FX + white key 15 / 16; keys send GM notes.
HOME + white key 16: the settings rows (DRUM KEYS, DRUM D#, DRUM G#, KEYS ON SCREEN). Doc 20 with both maps
(scripts/make-drum-keys.py), manual, docs 05. Simulator: 141 checks.

## 18 November 2026 — sounds in order, doc 20 (va: OpenVALive CORE e894943)

The synth sounds numbered in their played order (ACID 303 first); the scope's auto-gain shows every sound's shape.
New doc 20 (EN / FR): the sounds in order, their scope, the drum keys on a keyboard picture (General MIDI order).
targets/fm1/tests/sounds.txt makes the scope pictures. Simulator: 134 checks.

## 18 November 2026 — DRUMS 909, ACID 303 (va: OpenVALive CORE e9f8fc6)

DRUMS 909 after DRUMS 808; ACID named ACID 303; G# is a triangle; on a drum track kicks and open hat blink, snares and closed hat lit; PRESET in a played order, track 1 on ACID 303. Saved
sounds past DRUMS 808 move one up by themselves. Manual, docs 05, screenshots.

## 18 November 2026 — HOME and FX gestures, readable bars (va: OpenVALive CORE 092c24e)

HOME + key 1 / 2 / 3: PANIC / RESTART / STOP ALL; FX + key 1: the line's reset (both taken on release); bars white
on grey with bold black values; MACRO cyan; a gesture given up said on release (red, 1 s). Simulator: 134 checks.

## 18 November 2026 — recording a muted track, the bottom line (va: OpenVALive CORE e9919a0)

REC / PUNCH on a muted track replaces its loop and brings it back; bold yellow track number; gesture titles stay
while the button is held (given up: red); waiting sound dark orange, +SEL green; bottom line: page left, next page
right. Manual, screenshots.

## 18 November 2026 — SEL validates, PUNCH, GLO on release (va: OpenVALive CORE 4b9a224)

SEL holds the tracks layer, takes a waiting sound and points at a line (from A: swaps); FX turns the pages (the
app.h override is gone: fm1-base's names were right). EDIT held + keys: PUNCH. GLO + key taken on release. OCT
resizes a running loop. ENV / LFO lit when they can; values grey violet; SETUP pink, USER violet; no VOX.
Simulator: 132 checks. Manual, docs 05 and 19, screenshots.

## 18 November 2026 — look before you act (va: OpenVALive CORE b43e89d)

On a track, ARP / SEQ + key names the gesture, ARP / SEQ let go first applies it (mint), the key first gives it up;
SEQ tapped lets the loop go (on A: every loop); SEQ + OCT- / OCT+ resizes the loop. Simulator: 128 checks.

## 18 November 2026 — SEL and FX as printed, A swaps with a track, page colours (va: 881ddb8)

On the FM-1, fm1-base's B_FX is the printed SEL (seen on the device): `targets/fm1/app.h` sets BTN_TRACKS /
BTN_PAGES so the printed FX holds the tracks layer and the printed SEL the pages. From A, SEL held + SELECT, let
go: A and the track swap sounds and octaves (ENV / LFO on the track swap back / again). +SEL; page colours;
values centred, bold, split colour; a LOOP: red track and EDIT flickering; LEVEL 0–100; bars added repeat the loop; no KNOBS message on a page turn. Simulator: 123 checks.

## 18 November 2026 — FX tracks, SEQ perform, SEL pages; an octave per line (va: OpenVALive CORE 61a3ed5)

FX holds the tracks layer, SEQ the perform layer, SEL turns the pages; OCT- / OCT+ per line (T1..T4, A), kept
with USER sounds; no UNDO / REDO on A (live only); a running LOOP white on red and SEQ flickering; T1 everywhere;
VOX without the budget. Manual, docs 05, screenshots updated; simulator: 111 checks.

## 18 November 2026 — the live line (va: OpenVALive CORE dadae9a)

A, the live line under the four tracks (its own sound, live, with an arpeggiator); the gestures act on the selected
track, or on every track with A; per-track undo; loops let go on the grid; SEL = tracks layer (white key 5: MUTE
ALL 4), SEQ = pages; dim / lit lights; the value over its bar, selected track violet, A mint. Manual, docs 05 and
19, screenshots updated; simulator: 96 checks.

## 17 November 2026 — OpenVALive FM-1

OpenVALive becomes three repositories. This one (renamed OpenVALive_FM-1, history kept) keeps the FM-1 target,
its site, installers and prebuilt files. The synth, the Live Core and the app moved to OpenVALive_CORE, now
the `va/` submodule (`scripts/va.sh` / `va.ps1`: init, status, tags, update, use a tag, reset); the SMK-37 moved to
OpenVALive_SMK-37. New docs: 03 (how the synth is wired in) and 18 (rules: code, git, publishing). The desktop app
is released by OpenVALive_CORE. The entries below describe the whole project as it was.

## V0.4 "Modulation" (shipped in 0.1.0)

Tested by 170 Live Core checks, the FM-1 simulator (80 checks) and the SMK-37 host test (47); the demo render is
bit-identical (a sound without modulation runs exactly the code it ran before).

### VA engine
- **Modulation matrix**, 4 slots per sound: source (LFO1, LFO2, filter env, amp env, velocity, pressure, key,
  random per note, motion) -> destination (pitch, osc 2, PW, cutoff, reso, level, osc mix, filter env amount, LFO
  rates, delay) x amount (-100..+100 %). Control rate: a few multiply-adds per voice every 32 samples.
- **LFOs locked to the tempo**: FREE or 4 bars .. 1/32 (dotted and triplets), on the bar (the Live Core gives
  every engine the tempo and the beat). **RETRIG** (the first key restarts the cycle) and **ONE** (one cycle, then
  hold: an extra envelope).
- 16 parameters at the end (61 in all): saved sets and 0.3 user sounds load; `OLS_MAX_PARAMS` 61.
- Engine API: optional `clock` (tempo + beats) and `motion` (a lane the Live Core will play).

### FM-1 and SMK-37
- **SOUND EDIT** page (ARP + SEL; SMK-37: SHIFT + SELECT too): every parameter of the track's sound, named
  choices for the VA (waveforms, modes, LFO lengths, the matrix's sources and destinations); the keys still play.

## V0.3 "SMK-37" — 2026-11-17

Built by CI for the SMK-37 Elite and Pro, tested on the host with a fake SDK (47 checks); not yet run on a real
SMK-37. The FM-1 firmware is the V0.2 one, rebuilt (identity `FM-1_77000300`).

### CONTROL MAP (FM-1 and SMK-37)
- A **USER** knob page and a **CONTROL MAP** menu (GLO + SEL; on the SMK-37, hold the Bluetooth button) to give
  each control a target: track level, macros, MORPH, SWING, PUMP, effects (FILTER, RESO, DRIVE, DELAY, CHORUS,
  CRUSH, DECAY on one track, the selected one or all), a sound knob, TEMPO, BEND, aftertouch, a MIDI CC (0–127).
- SMK-37: 10 slots: K1–K4, the 4 faders (a third FADER BANK, USER, LED blinking), the pitch and mod wheels.
- Kept in the flash (its own object: FM-1 0xD4000; SMK-37 in the sectors already reserved).

### SMK-37 Elite / Pro (`targets/smk37`, GPL-3.0)
- The FM-1 app on M-VAVE's `smk37_open` SDK (route C, approved by the owner): M-VAVE's scanner reads each key's and
  pad's factory calibration; their screen driver; our audio interrupt, pads and storage.
- **37 keys** with velocity; the white keys are the layers' 16 slots while GLO / ARP / SEQ / FX / SAVE is held.
- **16 RGB pads**: PERFORM (the 16 perform effects; **pressure sets how far** filter, delay, drive and crush go) or
  PLAY (PAD/STEP: notes, drums from C2; pressure = aftertouch). Colours show the layer and what runs.
- **4 faders**: track levels, or (FADER BANK) the macros ENERGY SPACE TENSION DENSITY.
- Pitch wheel ±2 semitones, **mod wheel = MORPH**, pedal = sustain, 8th encoder = MASTER, SHIFT + K1–K4 = LIVE page,
  SHIFT + ENV = REDO, Bluetooth button = TAP (Bluetooth off).
- **MIDI OUT jack**: clock, start/stop and notes, as over USB: a Roland T-8 follows.
- Linux build (`build.py`: the SDK's compile flags and linker script, a package writer ported from `Package.cs`),
  Windows flash script (`FLASH-SMK37.bat`), host test in `tests/run_tests.sh`, CI builds both models.

### FM-1
- The canvas is 240 × 80 (the tallest band drawn): 31 KB of RAM back.
- Release zip for Windows (`OpenVALive-FM1-X.Y.Z.zip`): browsers often refuse a bare `.bat`.
- Release button: Actions > build > Run workflow with "release" ticked.

### Docs
- New: 20 SMK-37 (controls, install, T-8 sync, test plan), EN + FR. 17: route C decided.

## V0.2 "Live Core" — 2026-11-17

Tested by 152 unit checks and the fm1-base simulator (75 checks); not yet flashed on a real FM-1.

### Live Core (`core/live`)
- Master clock: internal tempo, MIDI clock in (smooth between pulses) and out, start/stop, swing.
- Sample-accurate sequencing: the render is cut at every tick (96 PPQN).
- Four tracks, each with its own loop length (1 step to 8 bars), mute and level; chance and ratchet per note.
- REC (overdub, optional 1/16 quantize), **CAPTURE** (the last phrase becomes the loop, in time, even with the
  transport stopped), undo/redo (8 steps).
- 8 scenes, **Morph** between two scenes, hold overrides by role (filter, drive, delay), stutter 1/4..1/32.
- **Creative Engine**: Mutate, Humanize, Fill, Simplify, Rotate, Reverse, Transpose, Expand, Contract, Chance,
  Ratchet, Euclid.
- Live sets ("OLSP" v1, CRC-32): sounds, loops, scenes, tempo; sets from 0.1-sized engines load.

### Sound
- Parameter smoothing (5 ms) in the VA engine: no clicks from knobs, MIDI CCs or Morph.
- An engine with no voice and no tail sleeps: four idle tracks cost almost nothing.
- **Phaser** (4 stages, feedback) in the VA engine; 3 new parameters at the end (saved sets stay compatible).
- **17 VA presets**: INIT, BASS, PAD, LEAD, ACID, STRINGS, BRASS, PLUCK, ORGAN, SUB, SWEEP, WIND, HOLD, WHALE,
  SCREECH, GRUNGE, DRONE.
- **DRUM engine**, all synthesised (808 family): kick, snare, clap, closed/open hat with choke, 3 toms, rim, cowbell;
  kits 808, TIGHT, LOFI, IRON. GM notes and an every-octave layout for the keys.
- Engine API: roles and macros, so performance gestures and knobs work on every engine; a sound bank.

### FM-1
- New controls: SELECT track, ALGO tempo, PLAY, REC, EDIT = CAPTURE, ENV/LFO = undo/redo, SEL knob pages
  (SOUND / LIVE), layers on the white keys (ARP creative, GLO scenes, FX perform, SEQ tracks).
- **Controller mode** (local off): keys and knobs only send MIDI (channel = track, CC 74 71 75 94).
- Following another machine (Roland T-8, a DAW): MIDI in time-stamped where it lands (steady tempo), MIDI IN
  channel ALL / 1..16 / CLOCK only (hold SEQ, turn PRESET), program change n recalls scene n + 1.
- Expression: key pressure and MIDI channel pressure open the filter and deepen the vibrato; sent out as
  channel pressure.
- The built-in speaker gets a 130 Hz low cut (headphones keep the full sound).
- **User sounds**: SAVE + white key 1–8 keeps a track's sound as USER 1–8 (saved in flash, on any track).
- **Metronome** (SEQ + REC) with a one-bar **count-in** for REC from stop; **tap tempo** (SEQ + PLAY).
- **Safe start**: HOME held at power-on skips loading the saved set.
- **DJ-style performance**: perform effects latch on a tap and last while held; LOOP 1 bar..1/32, FILTER SHUT/OPEN,
  DELAY THROW, DRIVE, CRUSH, BREAK, SOLO, DRUMS ONLY, ALL OUT, ALL FX OFF; tracks taken out come back on the next
  bar; scenes recalled while playing land on the next bar, as a cut or a 1/2/4-bar cross-fade (auto-Morph).
- A SETUP knob page for preparation: MIDI IN, XFADE, QUANTIZE, BARS.
- **Instrument macros** (MACRO page): ENERGY, SPACE, TENSION, DENSITY move many parameters of every track at once
  (by role, on top of the stored sounds) and the density of the loops.
- **PUMP**: sidechain from the drum track to the others (LIVE page).
- **Scene chain** (song mode): GLO + PLAY plays the stored scenes in turn, 4/8/16 bars each.
- ACID gets **accents**: velocity opens the filter (new VA parameter VEL FILTER).
- Underground / grunge sounds, all synthesised: HOLD (ship's hold), WHALE, SCREECH, GRUNGE, DRONE, and the
  DRUMS IRON kit; a **bitcrusher** in the VA engine (bits and rate).
- Screen: track and sound, tempo and transport, the four loops with playheads, knob pages.
- SAVE keeps the whole live set (two new flash objects); updating from 0.1 keeps the 0.1 sound on track 1.
- Firmware identity is now **FM-1_77** (FM-1_42 is MODELAR's); `fmhub.json` for The Firmware Hub.

### Computer
- The desktop app runs the Live Core: four tracks, drums, every gesture on the keyboard, `openvalive.set` files,
  a 4-track `--demo`.

### Docs
- New: 16 the Live Core, 17 publishing (Firmware Hub, releases, SMK-37), 18 future modes and forks (EN + FR).
- Manual, using the FM-1, desktop app rewritten for V0.2; new screenshots.


## V0.1 "Foundations" — 2026-11-17

First version, validated on a real FM-1.

### DSP core
- PolyBLEP oscillators (saw, PWM square, triangle), sub, noise.
- Trapezoidal ZDF state variable filter (LP, BP, HP, Notch).
- Exponential ADSR envelopes, 4-shape LFOs, rational tanh saturation.
- int16 delay with filtered feedback, Juno-style stereo chorus (I, II, I+II).
- Fixed (compile-time) or run-time sample rate.
- libm (PC) or fastmath (FM-1), builds without a C library.

### VA engine
- 4 voices, poly or mono legato with glide, voice stealing, load shedding.
- 40 normalised parameters, 4 presets (INIT, BASS, PAD, LEAD).
- Split into small files (api, params, presets, voices, render); audio bit-identical to the first version.

### Live core
- MIDI parser (running status, USB-MIDI), CC mapping.
- Timestamped SPSC event queue.

### FM-1
- App on fm1-base: velocity keys, encoders, presets, octave, oscilloscope (~11 ms window), CPU load, save,
  MIDI in USB/TRS, MIDI out USB, voice shedding. Code split into `src/`.
- Measured on the device: 4 % idle, ~5 % per voice, 26 % worst case.
- Manual and landing page for the fm1-base site; screenshots generated by a simulator script.

### Computer
- Desktop app for Windows / Linux / macOS (miniaudio; WinMM and ALSA MIDI; computer keyboard; offline render).
- C API with a tested example; PC simulator (demo, sweep, benchmark).
- Daisy Seed and Teensy templates (untested).

### Tooling
- 11 automatic tests; CI building the release firmware, browser emulator, web-installer site, desktop apps and
  releases (nightly, preview, tags).
- Automatic Windows install (WSL, build, Python 3.12, flash), WSL scripts, `scripts/update-prebuilt.sh`.
- `prebuilt/` with the firmware, installer, desktop apps and site.
- Documentation: 16 documents in English (`docs/_EN`) and French (`docs/_FR`).
