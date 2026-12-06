# 22 — At a glance: the screen keyboard, the help and the menus

Everything the FM-1’s screen shows, at a glance: the key colours, the two help pages at start, each layer of the keyboard with its keys’ names, the buttons, the set-up menus and the sound families. The screens come from the firmware itself (the FM-1 simulator; the SMK-37 draws the same, with NOTE in place of SEL).

## Key colours

| Colour | Meaning |
|---|---|
| **pink** | valid on release: let the menu button go first, then the key |
| **violet** | on (a track playing, an effect running…) |
| **mint** | ready: acts at once |
| **mint / pink in turn** | valid on release and on |
| **yellow** | pressed |
| **blue** | opens a set-up screen |
| **red** | muted track (SEL) |

Each key shows its name (3 characters at most, written top to bottom); a dark orange line marks each C.

## Help at start

Two pages in turn every 3 s. Notes leave them up; SEL (NOTE on the SMK-37) turns them off for good; any other button or a knob closes them and does its job. A logo cut short skips them; after three rounds (18 s) they go by themselves. OPTION CONTROL: HELP AT START.

<p><img src="../img/screen-help-1.png" width="320" alt="KEY COLOURS"> <img src="../img/screen-help-2.png" width="320" alt="IN PLAY"></p>

## The layers

Holding a layer button shows its keys. The FM-1 has 27 keys from F: the functions are on the same white and black keys, counted from the left.

### Tracks — SEL held

The mutes and MO act at once; the rest is valid on release (let SEL go first). A track unmuted while playing blinks fast until it comes back.

![Tracks](../img/keys-sel.png)

| Key | Function |
|---|---|
| **M U T E** | Mute / unmute tracks 1 to 4 |
| **MO** | MUTE OTHERS: the selected track alone; again: the mutes as they were |
| **AV** | White key 6: A VOL, the levels brought together |
| **RO< RO>** | Rotate: the loop's notes moved left / right |
| **REV** | Reverse: the loop backwards |
| **E3–E5** (yellow) | Euclid 3, 4, 5 hits |
| **E6–E8** | Euclid 6, 7, 8 hits |
| **MA** | Black key 1: MUTE ALL, the four tracks |
| **BAR / LP** | Black key 2: UNMUTE ON, a track unmuted comes back on the next bar (BAR) or at its loop's start (LP) |
| **LE** (blue) | Black key 3: LOOP EDIT, at once (violet) |
| **CLR** (red) | Black key 4: CLEAR TRACK, the selected track wiped |

### Perform — SEQ held

In groups: time (loops, slicer, delay), the filters, the sound (drive, crush), the cuts. Loops valid on release (OCT+ from L16: 1/32); the effects act at once. Held = while held, short tap = latched.

![Perform](../img/keys-seq.png)

| Key | Function |
|---|---|
| **L1** | Loop 1 bar |
| **L2 L4 L8** | Loops 1/2, 1/4, 1/8 |
| **L16** | Loop 1/16 |
| **SLC** (violet) | SLICER: the selected track cut in 1/16s (on A: the whole mix); OCT− / OCT+ longer / shorter |
| **DLY** (yellow) | Delay throw |
| **FL-** (orange) | Filter shut |
| **FL+** (orange) | Filter open |
| **DRV** (yellow) | Drive |
| **CRU** (yellow) | Crush |
| **BRK** (red) | Break: drums out |
| **SOL** (red) | Solo the track |
| **DRM** (red) | Drums only |
| **OUT** (red) | All out |
| **OFF** | Every effect off |

### Scenes — GLO held

Valid on release. Recalled on the next bar while playing (a cut or a cross-fade: XFADE). A scene keeps the tracks' sounds and mutes, not the loops; an empty one says EMPTY in red.

![Scenes](../img/keys-glo.png)

| Key | Function |
|---|---|
| **LOAD 1–8** | Recall scene 1 to 8 |
| **SAVE 1–8** (yellow) | Store scene 1 to 8 |

### Creative — ARP held

Valid on release (let ARP go first). ARP held + K1..K4, the loop playing: MOTION REC.

![Creative](../img/keys-arp.png)

| Key | Function |
|---|---|
| **MUT** | Mutate |
| **HUM** | Humanize |
| **FIL** | Fill |
| **SMP** | Simplify |
| **T-1** (red) | Transpose −1 |
| **T+1** (green) | Transpose +1 |
| **EXP** | Expand |
| **CON** | Contract |
| **CHA** | Chance |
| **RAT** | Ratchet |
| **O-** (red) | Octave − |
| **O+** (green) | Octave + |
| **MCL** (red) | Black key 1: MOTION CLEAR, at once |

### Home — HOME held

Valid on release. The set-up screens are blue; on the right the quick settings (lit when on).

![Home](../img/keys-home.png)

| Key | Function |
|---|---|
| **PNC** | PANIC: every note off |
| **RST** (green) | RESTART: from the top (sync) |
| **STP** (red) | STOP |
| **OPT** | White key 7: OPTION CONTROL |
| **SND** | White key 8: SOUNDS |
| **LE** | Black key 4: LOOP EDIT |
| **CKI** | White key 12: CLOCK IN, follows the external MIDI clock |
| **CKO** | White key 13: CLOCK OUT, sends the MIDI clock |
| **MID** | White key 14: FULL MIDI mode (controller) |
| **ORG / GM** | White keys 15 / 16: drum keys ORIGINAL / GM, kept at once |

### FX — FX held

The pages at once (in their colours, the one shown lit); RST and PAN valid on release. FX tapped: the next page.

![FX](../img/keys-fx.png)

| Key | Function |
|---|---|
| **SND MOO LIV** | Pages SOUND, MOOD, LIVE |
| **SET USR** | Pages SETUP, USER |
| **EQ** (orange) | Page EQ (DRUM EQ on a drum track) |
| **DST** (green) | Page DIST (synth lines and A) |
| **RST** (red) | Black key 3: FX RESET, the line as made (effects off, unmuted, octave 0) |

### Save — SAVE held

Valid on release. Title "T1 SAVE SOUND" (the selected track). The live set also saves itself when stopped; ALL blinks when something is to be saved.

![Save](../img/keys-save.png)

| Key | Function |
|---|---|
| **LOAD 1–8** | Load USER sound 1 to 8 on the track |
| **SAVE 1–8** (yellow) | Store the track's sound as USER 1 to 8 |
| **ALL** | Black key 6 (between LOAD 8 and SAVE 1): SAVE ALL, the whole live set at once |

### Rec — REC held

Held, while playing: the first key starts the punch, they all play.

![Rec](../img/keys-rec.png)

| Key | Function |
|---|---|
| **PCH** (red) | Every key: PUNCH, the old loop goes quiet and what the playhead passes is replaced, until REC is let go |

## The buttons

| FM-1 | SMK-37 | Alone | Held |
|---|---|---|---|
| **SEL** | **NOTE REPEAT** | takes a sound waiting | Tracks |
| **SEQ** | **SEQ** | lets the loop go | Perform |
| **ARP** | **ARP** | on A: arpeggio mode | Creative |
| **GLO** | **BT** | — | Scenes; GLO + SEL: MAP CONTROL |
| **HOME** | **PATCH** | panic | Home |
| **SAVE** | **PARA** | nothing | Save |
| **FX** | **FX** | next knob page | FX |
| **EDIT** | **GLOBE** | LOOP REC (ENV undoes it) | EDIT held: GRAB |
| **ENV / LFO** | **SCALE / CHORD** | UNDO / REDO | — |
| **PLAY / REC** | **PLAY / REC** | transport / record | REC held + keys: PUNCH |
| **OCT− / OCT+** | **OCT− / OCT+** | octave; family jump; loop ×2 / ÷2 | — |

## The set-up menus

On each, HOME (PATCH on the SMK-37) or the MENU row at the bottom goes back to the play screen.

### OPTION CONTROL

**Open:** HOME + white key 7, HOME let go first

PLAY MODE (LIVE / FULL MIDI), DRUM KEYS, the D# / G# percussions, KEYS ON SCREEN, HELP AT START, QUANTIZE (OFF / 1/16 / AUTO) and QUANT FORCE (how far a take's notes go to the grid, 60 % by default), the page a new sound brings on T1–T4 and A. SELECT picks the row, PRESET or ALGO changes the value, EDIT puts the default back.

<p><img src="../img/screen-option-1.png" width="240" alt="OPTION CONTROL"> <img src="../img/screen-option-2.png" width="240" alt="OPTION CONTROL"></p>

### SOUNDS

**Open:** HOME + white key 8

The sounds PRESET offers, family by family (green: offered). SEL takes a sound out or back, OCT− / OCT+ the whole family. The top line names the chosen sound.

<p><img src="../img/screen-sounds-1.png" width="240" alt="SOUNDS"> <img src="../img/screen-sounds-2.png" width="240" alt="SOUNDS"></p>

### LOOP EDIT

**Open:** HOME + black key 4, or SEL + black key 3 (at once)

The notes of the track's loop: POS, LEN, VEL, NOTE. REC deletes the note, EDIT adds one; EDIT + keys: a chord.

<p><img src="../img/screen-loopedit.png" width="240" alt="LOOP EDIT"></p>

### MAP CONTROL

**Open:** GLO + SEL

The order of the knob pages in FX's turn (and which are in it), then what each knob of the LIVE, EQ and USER pages controls.

<p><img src="../img/screen-map-1.png" width="240" alt="MAP CONTROL"> <img src="../img/screen-map-2.png" width="240" alt="MAP CONTROL"></p>

### DIST

**Open:** FX, after EQ (a synth line or A)

The line's distortion, each track its own: K1 MODE (TUBE soft, HARD clip, FOLD wavefolder), K2 DRIVE, K3 CRUSH, K4 VOLUME. With DRIVE at 0 the mode changes nothing.

<p><img src="../img/screen-dist.png" width="240" alt="DIST"></p>

### SOUND EDIT

**Open:** ARP + SEL

Every parameter of the line's sound: oscillators, filter, envelopes, then the modulation matrix. SELECT picks, PRESET changes, ALGO fine.

<p><img src="../img/screen-sedit-1.png" width="240" alt="SOUND EDIT"> <img src="../img/screen-sedit-2.png" width="240" alt="SOUND EDIT"> <img src="../img/screen-sedit-3.png" width="240" alt="SOUND EDIT"></p>

## The sounds

PRESET goes through them in this order, OCT− / OCT+ jump from one family to the next; each sound is described in [doc 20](20-sounds-and-drum-keys.md).

| Family | Sounds |
|---|---|
| **F1 ACID** | 1 ACID 303, 2 SQUELCH, 3 ACID SQUARE, 4 ACID DEEP, 5 ACID SCREAM, 6 TALK |
| **F2 BASS** | 7 BASS, 8 SUB, 9 REESE, 10 PSY BASS, 11 DEEP SUB, 12 BOOM, 13 RUBBER, 14 WOBBLE |
| **F3 DRUMS** | 15 DRUMS 808, 16 DRUMS 909, 17 DRUMS TIGHT, 18 DRUMS LOFI, 19 DRUMS IRON |
| **F4 PERC** | 20 PLUCK, 21 BLEEP, 22 CLICK, 23 METAL, 24 PLATE, 25 BLIP, 26 DROPS |
| **F5 LEAD** | 27 LEAD, 28 GOA LEAD, 29 HOOVER, 30 ARP, 31 RAVE SAX, 32 BRASS, 33 BAGPIPE, 34 INIT |
| **F6 KEYS** | 35 STAB, 36 DEEP STAB, 37 DUB CHORD, 38 POLY, 39 ORGAN, 40 VINTAGE KEYS, 41 LUTE |
| **F7 SOFT** | 42 PAD, 43 STRINGS, 44 DEEP PAD, 45 STRINGS 70, 46 CHOIR, 47 SWEEP, 48 FLUTE, 49 WHALE |
| **F8 FX** | 50 RISER, 51 DOWNLIFTER, 52 NOISE, 53 ZAP, 54 LASER, 55 DUB SIREN, 56 SHAKER, 57 RAIN, 58 THUNDER |
| **F9 DARK** | 59 DRONE, 60 RUMBLE, 61 WIND, 62 HOLD, 63 CREAK, 64 GRUNGE, 65 SCREECH |
| **US USER** | USER 1–8: your sounds, named after their origin ("U3 ACID 303", "U3 -- NA --" when it is unknown) |
