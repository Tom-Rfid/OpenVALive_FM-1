# 05 — Using the FM-1 (0.3)

The illustrated manual published with the firmware is [`targets/fm1/docs/MANUAL.md`](../../targets/fm1/docs/MANUAL.md).
This page is the quick reference. Recording loops step by step, with diagrams and examples:
[06 — Recording live](06-recording-live.md). How the loops, CAPTURE and the Creative Engine work inside:
[16 — The Live Core](https://github.com/Tom-Rfid/OpenVALive_CORE/blob/dev/docs/_EN/16-the-live-core.md).

![At rest](../../targets/fm1/docs/img/01-ready.png) ![Four tracks playing](../../targets/fm1/docs/img/05-pad.png)

## Controls

| Control | Action |
|---|---|
| **Keys** | play the selected track, with velocity; also out over USB-MIDI (channel 1) |
| **SELECT** (turn) | track 1 to 4 |
| **PRESET** (turn) | sound of the track: the 81 factory sounds family by family (ACID, BASS, DRUMS, PERC, LEAD, KEYS, SOFT, FX, DARK: [20](20-sounds-and-drum-keys.md)), then USER 1–8 |
| **ALGO** (turn) | tempo, 20 to 300 BPM (the title says TEMPO; the BPM shows bright on the right with MASTER and CPU) |
| **K1..K4** | the knob page (below) |
| **FX** | next knob page (SOUND / MOOD cyan / LIVE mint / SETUP pink / USER violet / EQ orange / DIST green); **FX + white keys 1–7**: that page at once |
| **SEL** | held: the tracks layer (below); pressed: takes a sound waiting (**+SEL**); held + SELECT: point at a line, let go: select it — from A (SEL lit): **swap** A and that track (sounds, effects, octaves; ENV on the track swaps back). The title says it ("SWAP TRACK A <> T2", "SELECT LINE T3"; the screen keyboard steps aside); OCT− or OCT+ with SEL still held gives it up, SELECT starts again |
| **SELECT past track 4** | **A**, the live line: the keys play A's own sound live (PRESET), not recorded; ARP tapped = arpeggio UP / DOWN / UP-DOWN / RANDOM; gestures act on every track |
| **PLAY** | play / stop |
| **REC** | record into the track while playing (on release); a take is one undo step. **REC held + keys** (any key, playing): **PUNCH**, the track's old loop goes quiet and what the playhead passes is replaced by what you play, until REC is let go ("PUNCH DONE", REC not toggled; ENV undoes it). To clear a track: SEL's CLEAR TRACK |
| **EDIT** | tapped while playing: **LOOP REC**, bar line to bar line: EDIT blinks fast and the red infinity sign shows. The take **starts on the bar line nearest the press** (half a bar either side: late in a bar, on the next "1"; early, on that bar's "1", with what you played since; a note an 8th before the "1" falls on it); the line paints green from there and the track's old loop goes quiet. **EDIT again** (or a menu button: SEL, SEQ, ARP, GLO, HOME, SAVE, FX, PLAY, REC; or another line) **ends it on the bar line nearest that press**: late in a bar, the bar is finished first. Any length from 1 to 12 bars (3, 5, 7 too; at 12 it ends by itself). On the right of the line: its bars and the next guide, a multiple of the track's loop ("3/4 BARS" orange, "4 BARS" mint: the length that fits). Then "LOOP CAPTURED T1 5 BARS" (ENV undoes it); no note: "NO NOTE", nothing changes. **Held 0.4 s: GRAB**: nothing to arm, the phrase you just played (back to a silence of a bar) becomes the loop, from the bar line at its first note to the bar line nearest the press |
| **ENV / LFO** | UNDO / REDO (8 steps) of the selected track; none on A (live only) |
| **SAVE** + **6th black key** (F#4, between LOAD 8 and SAVE 1), SAVE let go first | **SAVE ALL**: the whole live set (sounds, loops, scenes, tempo...), in steps over about a second, only what changed; the key blinks when something is to be saved, SAVE blinks while it saves. SAVE alone saves nothing. **The live set also saves itself**: stopped, 3 s after the last change (switch off after a STOP) |
| **SAVE + white key 1–8** / **9–16**, SAVE let go first (title "T1 SAVE SOUND") | **LOAD** USER 1–8 on the selected line, at once even while its loop plays (on a screen keyboard: violet = a sound to load, grey = empty) / **SAVE** the line's sound as USER 1–8 (on A: A's own sound) (pink; mint / pink in turn = one there already, replaced) |
| **SEL + REC / SEL + PLAY** | metronome / tap tempo. REC and LOOP REC (EDIT) only while playing: at STOP, “PLAY FIRST” |
| **HOME held at power-on** | safe start: the saved set is not loaded |
| **HOME** + white key 1 / 2 / 3, HOME let go first | PANIC / RESTART (every track from its start) / STOP ALL |
| **HOME** + white keys 12 / 13 / 14 / 15 / 16, HOME let go first | the quick settings: CLOCK IN / CLOCK OUT / FULL MIDI / drum keys ORIGINAL / GM (lit when on; the drum keys kept at once, [20](20-sounds-and-drum-keys.md)) |
| **FX** + the 3rd black key (A#3), FX let go first | **FX RESET** ("FX RESET T1"): the line as made, effects off, unmuted, octave 0, level unity |
| **HOME** + white key 7 (E4), HOME let go first | **OPTION CONTROL**: DRUM KEYS (ORIGINAL / GM), **PERC 1–4** (each D# / G# key of the drum keyboard its own percussion: G#3, D#4, G#4, D#5; COWBELL, CLAP, TRIANGLE, RIM, PEDAL HAT, BELL HIGH, BELL LOW, TRI MUTE, TAMBOURINE, CLAVES), KEYS ON SCREEN, **HELP AT START** (the help pages after the logo), **QUANTIZE** (OFF / 1/16 / AUTO) and **QUANT FORCE** (0–100 %, see Quantize below), **T1–T4 / A NEW SOUND** (the page a new sound on that line brings: KEEP or a page). EDIT: the row's default |
| **GLO + SEL** | **MAP CONTROL**: the knob pages in FX's order (PRESET moves one, ALGO shows / hides it), then what K1–K4 do on MOOD, LIVE, EQ and USER (PRESET the target, ALGO the option; a changed one in cyan). Among the targets **PAN**: a knob puts a track left / right in the stereo field (notched in the middle), the FM-1's stereo control. EDIT: the row's default. The last row of SOUNDS, MAP CONTROL and OPTION CONTROL (MENU) goes from one to the next with PRESET or OCT; any menu button closes and keeps |
| **PRESET**, then OCT− / OCT+ within 2 s (or while a sound waits for SEL) | jump to the previous / next **family** of sounds, shown before the name: F1 ACID, F2 BASS, F3 DRUMS, F4 PERC (short tones), F5 LEAD, F6 KEYS (stabs, chords, keys), F7 SOFT (pads, strings, choir), F8 FX (risers, zaps, weather), F9 DARK (drones, the harsh ones), then USER |
| **FX** (tap) on a drum track | the pages go round SOUND → MOOD → LIVE → SETUP → USER → **EQ** → **DRUM EQ** (red; the order and the pages shown: MAP CONTROL): K1 BASS, K2 TREBLE, K3 the kick's level, K4 the hats' (a synth track skips it) |
| **FX** (tap) on a synth track or A | after EQ, **DIST** (green; a drum track skips it): K1 **MODE** TUBE (soft, the drive every sound had) / HARD (hard clip) / FOLD (wavefolder), K2 DRIVE, K3 CRUSH, K4 VOLUME; each track its own (the sound's parameters); with DRIVE at 0 the mode changes nothing |
| **HOME** + white key 8 (F4), HOME let go first | **SOUNDS**: which sounds PRESET offers. The screen stays open with HOME let go (both hands free). One line a family F1–F9: the whole line red = family hidden, “F2” blue = partly, green = all offered; a square a sound; on the chosen line, the chosen sound's name (and under the title its place “3/5”, its family and ON / HIDDEN). Each family's name takes its colour. SELECT the line, PRESET the sound, SEL offered (green) / hidden (red), OCT− / OCT+ the whole family hidden / offered. Last line **→ NEXT PAGE** (the help says "<- PRESET ->"): PRESET or OCT goes on to **MAP CONTROL** (OCT−: **OPTION CONTROL**), which have the same last line; a list longer than the screen has a scroll bar on the right. Any menu button (HOME, FX, ARP, SEQ, GLO, SAVE) closes and saves. A hidden sound still plays where it is; PRESET and the family jumps skip it |
| **HOME** + the 4th black key (C#4), HOME let go first, or **SEL** + the 3rd black key (A#3), at once | **LOOP EDIT** of the selected track: SELECT goes from note to note (it sounds), a key gives it its pitch, K1 position (1/16), K2 length, K3 velocity, K4 pitch; REC takes the note out, EDIT adds one a 1/16 later, **EDIT held + keys** add notes at the same place (a chord); PLAY plays on; HOME or SEL back. The whole edit is one UNDO (ENV) |
| **OCT− / OCT+** | octave of the selected line, −3 to +3 (T1..T4 and A each their own; a USER sound brings back its octave); a LOOP running: ×2 / ÷2 |
| **MASTER** | volume |

### Knob pages

| Page | K1 | K2 | K3 | K4 |
|---|---|---|---|---|
| SOUND, synth | CUTOFF | RESO | ENV | FX (delay) |
| SOUND, drums | TUNE | DECAY | CUTOFF | DRIVE |
| SOUND, controller mode | CC 74 | CC 71 | CC 75 | CC 94 |
| MOOD (the selected track's own) | ENERGY | SPACE | TENSION | DENSITY |
| LIVE | MORPH (between the last two scenes recalled: the sound only, the mutes stay yours) | SWING | PUMP (sidechain) | LEVEL (0–100, 67 = unity) |
| SETUP (preparation) | MIDI IN | XFADE (cut, 1, 2, 4 bars) | — (free; QUANTIZE: OPTION CONTROL) | BARS (1–8; bars added repeat the loop) |
| USER | what you gave them (MAP CONTROL) | | | |
| EQ (the master, orange) | BASS (±12 dB, 120 Hz) | MID (±12 dB) | TREBLE (±12 dB, 8 kHz) | MID FREQ (250 Hz – 4 kHz) |

MOOD, LIVE and EQ's knobs can be given other targets in MAP CONTROL, like USER's. MOOD (formerly MACRO) and the
knobs on the selected track (USER's effects on SEL TRK, LEVEL, PAN) keep a value per track: back on a track, its own
values. **FX held + a knob**, on every page but SETUP: the knob turns the selected track as usual, and every other track
goes toward that value at its own pace, on it after five detents ("ALL 1/5" … "ALL ON IT"); the bars are mint while FX
is held, and FX let go then turns no page.

A sound taken (SEL): the title stays as it was while it waited ("T1 BLEEP"), green and still, with a check mark.

### Hold a layer button + a white key (F3 = key 1 ... G5 = key 16)

| Layer | Keys |
|---|---|
| **ARP** creative | 1 MUTATE · 2 HUMANIZE · 3 FILL · 4 SIMPLIFY · 5/6 TRANSPOSE −/+ · 7 EXPAND · 8 CONTRACT · 9 CHANCE · 10 RATCHET · 11/12 OCTAVE −/+ — strength = CREATIVE FORCE (OPTION CONTROL: VEL = the key's velocity, or 0–100 %); on a track, let ARP go before the key to apply (mint), the key first to give up. ARP (or REC) held + **K1..K4**, the loop playing: **MOTION REC** (that knob's lane; MOTION K1..K4 in OPTION CONTROL); ARP + 1st black key (F#3): **MOTION CLEAR**. Every gesture in detail: [21](21-fm1-smk37-controls.md) |
| **GLO** scenes (GLO let go before the key = taken, the key first = given up) | 1–8 **LOAD** scene 1–8 (playing: on the next bar, cut or cross-fade; an empty one: EMPTY in red) · 9–16 **SAVE** scene 1–8 (pink on a screen keyboard). A scene keeps every track's sound and the mutes, not the loops · GLO + PLAY scene chain · ARP + SEL **SOUND EDIT** (every parameter of the track's sound: waves, filter, envelopes, tempo-locked LFOs, modulation matrix) · GLO + SEL **MAP CONTROL** (what the USER page's 4 knobs do: an effect, a level, a macro, a MIDI CC…) · GLO + ALGO bars per scene |
| **SEQ** perform: title "∞ DIV / FILTER". The loops (keys 1–5), on a track: SEQ let go before the key = on, latched, again = off (on A: at once); SEQ tapped = the loop lets go; OCT−/OCT+ = loop ×2 / ÷2, OCT+ from 1/16 reaches **1/32** (no key). The effects and breaks (6–16) act **at once**: hold = while held, tap = latched | In groups. Time: 1–5 LOOP 1 bar…1/16 · 6 **SLICER** (the selected track cut in 1/16s, on the beat; on A: the whole mix; OCT− / OCT+ while it runs: 1/4 … 1/64) · 7 DELAY THROW. Filters: 8 FILTER SHUT · 9 FILTER OPEN. Sound: 10 DRIVE · 11 CRUSH. Cuts: 12 BREAK · 13 SOLO · 14 DRUMS ONLY · 15 ALL OUT. 16 ALL FX OFF — tracks taken out come back on the next bar; a LOOP running: its track turns red, SEQ flickers; an effect taken: white on green at the bottom, 0.5 s |
| **SEL** tracks | 1–4 mute, at once (lit: playing; off: muted; fast blink: unmuted, waiting for the next bar) · 5 **MO** MUTE OTHERS (the selected track alone; again: the mutes as they were), at once · 6 to 16 **valid on release** (SEL let go first, the key still held), like ARP / SEQ / GLO: 6 **A VOL** (below) · 7 / 8 ROTATE < / > · 9 REVERSE · 10 (free) · 11–16 EUCLID 3..8 hits / 16. Black keys: **1st (F#3) MUTE ALL 4** (A plays on; fast blink while all are out) · **2nd (G#3) UNMUTE ON** BAR / LP (an unmute while playing comes back on the next bar, or at the start of the track's own loop; kept) · **3rd (A#3) LOOP EDIT**, at once (violet key, LE in blue) · **4th (C#4) CLEAR TRACK** (red; valid on release; A: every track). **A VOL** (6th white key, D4, valid on release): the playing tracks' levels and A's go to one level — the 2 middle ones averaged with 4 tracks, the 2 loudest with 2 or 3 — step by step over the longest loop (a 4-bar loop: 4 bars), then it stops (again: stopped; a LEVEL turned by hand stops it; the key swells slowly, 2 s, while it runs; “A VOL” at the right of the SEL title) |

## The screen

```
T4  DRUMS 808            120 BPM
                     6%     PLAY
───────────────────────────────── oscilloscope
1 ▬  ▬   ▬  ▬  │  ▬   ▬          the four loops, the playhead,
2 ▬▬    ▬▬   ▬▬│     ▬▬          the selected track in white,
3 ▬    ▬▬▬     │   ▬             a muted one dim
4              │
CUTOFF  RESO   ENV    SEQ
55      20     58     25
            OCT +0       SOUND
```

## Recording: four gestures (step by step: [06](06-recording-live.md))

Everything records while the transport plays (stopped: "PLAY FIRST"), on the selected track, always from bar line
to bar line. Each take is one undo step: ENV undoes it, LFO puts it back.

| I want to… | Gesture | What happens |
|---|---|---|
| **make a new loop** | **EDIT tapped**, play, **EDIT tapped** again | **LOOP REC.** The take starts on the bar line nearest the first press and ends on the bar line nearest the second, half a bar either side: press a little late and it starts on the next "1"; a little early and what you just played is in. Pressed late at the end, the bar being played is finished first. 1 to 12 bars (3, 5, 7 too). The track's old loop goes quiet while you play. On the right of the line: "3/4 BARS" (orange: 3 bars, the next guide at 4, a multiple of the track's loop), "4 BARS" in mint: the length that fits the other loops. |
| **keep what I just played** | **EDIT held** 0.4 s | **GRAB.** Nothing to arm: the phrase you just played (back to your last bar of silence, 12 bars at most) becomes the loop, from the bar line of its first note to the bar line nearest the press. For free playing: jam, and grab the good bit. |
| **replace a passage** | **REC held** + keys | **PUNCH.** From the first key, the track's old loop goes quiet and what the playhead passes is replaced by what you play, until REC is let go ("PUNCH DONE"). |
| **add a layer** | **REC tapped** | **Overdub.** The loop runs and every pass adds what you play; REC again ends it. |

Tip: GRAB is easiest on an empty or muted track (the phrase becomes the loop without the old one in the way). On a track that plays, it replaces its loop: playing live over it then grabbing is a way to start a new layer.

Motion: **ARP or REC held + K1..K4**, the loop playing, records that knob's motion lane (a bar of movement, round
and round), aimed where MOTION K1..K4 says in OPTION CONTROL (CUTOFF, RESO, DELAY, PW at first); the notes stay as they
are. The track's line shows it in cyan while playing (violet stopped). ARP + the 1st black key clears it.

In OPTION CONTROL: **DELAY TIME SYNC** (the delays in note lengths at the tempo, the default) or FREE, **REVERB**
(a master reverb, OFF to 100 %) and **REVERB SIZE** (ROOM / HALL). A track unmuted while playing comes back on the next
bar (its number blinks until then). The SLICER perform key is the rhythmic gate (it cuts the second half of each
slice, in time).

Then LOOP EDIT (HOME + black key 4, or SEL + black key 3) shows the loop note by note.

## Quantize: the loops in time, still played

When a take ends (REC off, CAPTURE, STOP), its notes are recalled to the grid in two steps:

1. **The start**: the take's first note goes on the nearest 16th, and the whole take moves with it. The gaps between
   your notes stay as you played them.
2. **The force**: each note then goes part of the way to its own 16th. QUANT FORCE says how far: **0 %** leaves your
   playing as it is, **100 %** puts every note on the grid (the "robot" sound), **60 %** (the default) brings a note
   played 30 ms late to 12 ms late: in time, and still played.

A note a third of a 16th or more from the grid (a triplet, a note pushed on purpose) stays where it is; a flam (two
hits within ~25 ms) moves as one. **AUTO** (the default) also finds rolls, three hits or more much closer than a
16th, and puts them on the 32nd or the 16th triplet, whichever their pace is nearer. **1/16** keeps the 16th
everywhere; **OFF** leaves everything as played. While the take runs you hear it as you play it; UNDO takes the whole
take back.

QUANTIZE and QUANT FORCE are settings, not live controls: **OPTION CONTROL** (HOME + white key 7), kept with the
settings (a live set opened does not change them). EDIT on either row: AUTO at 60 %.

## The band

| Track | Sound | Voices |
|---|---|---|
| 1 | ACID 303: TB-303 style, glide, accents | 4 (ACID itself is mono) |
| 2 | BASS: mono legato + glide, saw + sub, drive | 1 |
| 3 | LEAD: mono, PWM square + saw, vibrato, delay | 2 |
| 4 | DRUMS 808: kick, snare, clap, hats, toms, rim, cowbell (every octave: C kick, D snare, F# hat, G# triangle, A# open hat...) | — |

Any track can take any sound (PRESET). 11 voices in all keep four busy tracks inside the CPU; above 90 % a voice
is dropped from the busiest track.

## MIDI

In (**USB** and the **TRS jack**, all channels): plays the selected track and is recorded and captured like the
keys; CC 74/71 cutoff/resonance, 73/72 attack/release, 5 glide, 1 vibrato, 93/94 chorus/delay, 120/123 all off;
pitch bend ±2. **MIDI clock** in (start, stop, continue, tempo) when CLOCK IN is on.

**Controller mode** (HOME + white key 14, "local off"): the keys and knobs only send MIDI (channel = track
number, knobs = CC 74 71 75 94); the loops keep playing inside. The FM-1 becomes a MIDI keyboard.

Out (**USB** only, the FM-1 has no MIDI OUT jack): keys on the selected track's channel, the loops of tracks 1–4 on channels 1–4,
MIDI clock and start/stop when CLOCK OUT is on (the clock goes on with the transport stopped, so the other machine shows the
tempo). CLOCK IN and CLOCK OUT are kept by SAVE ALL. The device shows up as "OpenVALive FM-1".

### Sync with a drum machine (Roland T-8...) or a DAW

- **T-8 leads** (no computer): T-8 MIDI OUT → FM-1 MIDI IN (TRS). On the FM-1: HOME + white key 12 (CLOCK IN), and
  hold SEL + turn PRESET to **CLOCK only** (the T-8 also sends its notes: bass on channel 2, drums on 10). Press
  START on the T-8.
- **FM-1 leads**: its clock goes out over USB only (no MIDI OUT jack): through a computer or a USB MIDI host box to
  the T-8, whose "MIDI Clock Sync" is on AUTO, USB or MIDI. On the FM-1: HOME + white key 13 (CLOCK OUT).
- Cables: the T-8 uses **TRS MIDI Type A**. If a plain TRS cable gives nothing, use DIN adapters. The T-8's SYNC
  jacks (analog pulses) cannot be read by the FM-1.
- Incoming MIDI is time-stamped where it lands, so the tempo is followed without jitter.
- Program change n recalls scene n + 1; channel pressure (or pressing a key harder) opens the filter.

## USB audio

fm1-base includes USB audio: the FM-1 is also a **sound card** for the computer. Record it directly in your DAW.
With nothing in the headphone jack, the speaker gets a 130 Hz low cut (it cannot play deeper bass, only distort it).
