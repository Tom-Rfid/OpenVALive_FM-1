# 20. Les sons et les touches de batterie

PRESET fait défiler les 66 sons d'usine dans cet ordre (neuf familles par caractère, F1–F9 : ACID, BASS, DRUMS, PERC, LEAD, KEYS, SOFT, FX, DARK, les plus joués en premier dans chacune ; puis USER en « US » ; OCT− / OCT+ sautent de l'une à l'autre, SOUNDS choisit ceux que PRESET propose), puis USER 1–8 : le son d'une piste tel que tu l'as réglé (boutons, SOUND EDIT), gardé avec SAVE + touches blanches 9–16, rechargé avec SAVE + 1–8 ou PRESET. Leur nom dit d'où ils viennent : « U3 ACID 303 » (U = USER).

L'ordre, les familles et les sons compilés viennent du `sounds.conf` d'OpenVALive CORE (une ligne par son ; `~` caché au départ, `-` laissé hors du firmware) : voir le guide des forks du CORE, section 3b. Un son garde son numéro quel que soit l'ordre.

La piste 1 démarre sur **ACID 303** (pistes 2, 3, 4 : BASS, LEAD, DRUMS 808). A joue les sons de synthé et les sons
USER qui contiennent un synthé. La même liste sur le FM-1 et le SMK-37. Chaque bouton et touche du FM-1 :
[05](05-utilisation-fm1.md).

![L'oscilloscope de quelques sons : ACID 303, SUB, BRASS, PAD, GRUNGE, SCREECH, WHALE, INIT, DRUMS TIGHT](../img/fm1-sounds.png "Les sons à l'oscilloscope")

L'oscilloscope ci-dessus montre une note grave de chacun (il ajuste son gain : un son doux montre aussi sa forme) :
la scie résonante d'ACID, l'onde ronde de SUB, la scie de BRASS, le chorus de PAD, GRUNGE saturé et écrasé, le filtre
qui siffle de SCREECH, le son pur de WHALE, les deux scies d'INIT, une grosse caisse.

| # | Son | Famille | Ce que c'est |
|---|---|---|---|
| 1 | **ACID 303** | F1 acid | façon TB-303 : une scie, forte résonance, enveloppe courte, glide ; les notes jouées fort ouvrent le filtre (accents), les notes qui se chevauchent glissent. |
| 2 | **SQUELCH** | F1 acid | entre acid et techno : un carré, le filtre très résonant refermé à chaque note, l'accent à la vélocité, saturé, glissé sur les notes liées. |
| 3 | **ACID SQUARE** | F1 acid | l'autre onde du 303 : un carré, plus creux, le même « squelch » et le glide. |
| 4 | **ACID DEEP** | F1 acid | l'acid ronde et hypnotique : filtre bas, déclin long, glide plus long, un peu d'écho (minimale, dub techno). |
| 5 | **ACID SCREAM** | F1 acid | l'acid qui crie : résonance au bord, enveloppe de filtre courte et forte, drive poussé. Pour les montées. |
| 6 | **TALK** | F1 acid | une scie dans un passe-bande étroit qui oscille à la croche : un « yoi » de voyelle, avec le glide et la saturation de l'acid (un seul filtre : une approche d'un vrai formant). |
| 7 | **BASS** | F2 bass | mono legato avec glide : scie + sous-octave, filtre résonant claquant, saturation. |
| 8 | **SUB** | F2 bass | triangle rond et sa sous-octave, un peu de saturation. |
| 9 | **REESE** | F2 bass | la Reese du drum & bass : deux scies désaccordées l'une contre l'autre, filtre bas, mono. |
| 10 | **PSY BASS** | F2 bass | la basse psytrance : deux scies très légèrement désaccordées et un sub fort, un claquement de filtre, saturée ; elle tient tant que la touche est tenue (des notes courtes donnent les lignes roulantes K-B-B-B). |
| 11 | **DEEP SUB** | F2 bass | la basse profonde du dub : ronde, sub-oscillateur à fond, presque pas de filtre. |
| 12 | **BOOM** | F2 bass | une grosse basse façon 808 : triangle rond et sub, la hauteur qui descend un peu à l'attaque, longue tenue, un peu de saturation. |
| 13 | **RUBBER** | F2 bass | la basse minimale : triangle et carré, un filtre bas résonant qui s'ouvre d'un coup à chaque note, courte et rebondie. |
| 14 | **WOBBLE** | F2 bass | un LFO au tempo (1/8, repart à chaque note) ouvre et ferme le filtre : le wobble dubstep / DnB. |
| 15 | **DRUMS 808** | F3 batteries | boîte à rythmes façon analogique : grosse caisse ronde, caisse claire douce, charleys, clap, toms, rim, cowbell, triangle. |
| 16 | **DRUMS 909** | F3 batteries | façon 909 avec les mêmes voix : grosse caisse plus haute et plus courte avec son clic, caisse claire qui claque, charleys métalliques brillants (calculés, pas d'échantillons). |
| 17 | **DRUMS TIGHT** | F3 batteries | court et percutant, pour les motifs rapides. |
| 18 | **DRUMS LOFI** | F3 batteries | sombre et saturé. |
| 19 | **DRUMS IRON** | F3 batteries | industriel : grave, métallique, distordu, longs charleys qui grésillent. |
| 20 | **PLUCK** | F4 perc | une attaque brillante qui retombe sur un son doux tenu avec la touche, un relâchement qui résonne, chorus et échos. |
| 21 | **BLEEP** | F4 perc | le « bleep » minimal : un son rond, court et aigu, dans un ping-pong d'échos. |
| 22 | **CLICK** | F4 perc | la petite percussion accordée de la minimale : un carré et un souffle de bruit dans un passe-bande étroit qui suit la touche. |
| 23 | **METAL** | F4 perc | un carré et une scie à une neuvième, un peu désaccordés, dans un passe-bande qui sonne : du métal frappé (aigu) ou du bois (grave), qui résonne tant que la touche est tenue et après. Proche d'une percussion FM, sans FM. |
| 24 | **PLATE** | F4 perc | une plaque de métal frappée qui résonne : deux carrés à un intervalle étrange dans un passe-bande qui chante, une longue résonance, chorus et écho sombre. |
| 25 | **BLIP** | F4 perc | un tout petit carré, chaque note une hauteur et une brillance au hasard : des motifs rapides et glitchés derrière le mix. |
| 26 | **DROPS** | F4 perc | des gouttes d'eau : un son rond dont la hauteur remonte en s'éteignant (le « ploc »), chacune un peu différente, un écho ; joué vite ou en arpège : un ruissellement. |
| 27 | **TRIBAL** | F4 perc | un tambour à main (djembé, tom) : la hauteur tombe de quelques demi-tons à la frappe, une claque de bruit, une peau courte ; chaque coup un peu différent, plus doux joué léger. |
| 28 | **LEAD** | F5 lead | mono legato : carré à largeur modulée + scie une octave au-dessus, vibrato, delay. |
| 29 | **GOA LEAD** | F5 lead | le lead psytrance / goa : une scie et un carré une octave au-dessus, filtre résonant, vibrato, glissé, long écho. |
| 30 | **HOOVER** | F5 lead | le « hoover » rave / hard techno : deux scies très écartées, les deux chorus, un glissé lent, saturé. |
| 31 | **ARP** | F5 lead | taillé pour les arpèges rapides et hypnotiques : scie et carré, filtre claquant, corps court, un écho. |
| 32 | **RAVE SAX** | F5 lead | le sax rave / house des années 90, cuivré : deux scies proches, le filtre soufflé grand ouvert à l'attaque puis qui se pose (le « blat » d'un cuivre), la hauteur qui monte dans la note, un souffle, de la saturation, vibrato, un écho. |
| 33 | **BRASS** | F5 lead | le filtre s'ouvre après l'attaque, comme un souffle. |
| 34 | **BAGPIPE** | F5 lead | une cornemuse électro : deux scies à une quarte (le bourdon sous le chalumeau), un filtre nasillard résonant, saturée, tenue. |
| 35 | **INIT** | F5 lead | deux scies légèrement désaccordées : un départ neutre pour SOUND EDIT. |
| 36 | **STAB** | F6 keys | le « stab » d'accord house / techno : deux scies et un peu de sub, une attaque de filtre claquante, puis un corps qui tient avec les touches, chorus, un écho. Joue des accords. |
| 37 | **DEEP STAB** | F6 keys | le stab deep house, plus rond et plus chaud que STAB : carré et scie, un claquement de filtre doux, un corps qui tient avec les touches. |
| 38 | **DUB CHORD** | F6 keys | l'accord dub techno : deux scies, un filtre sombre et feutré, un corps court jeté dans un long écho sombre qui tourne. Joue des accords, courts. |
| 39 | **POLY** | F6 keys | des accords chauds façon Juno : deux scies légèrement désaccordées, filtre à moitié ouvert, attaque douce, les deux chorus. |
| 40 | **ORGAN** | F6 keys | triangle + carré une octave au-dessus + sub, chorus II en guise de cabine tournante. |
| 41 | **VINTAGE KEYS** | F6 keys | un piano électrique des années 70 : une attaque de cloche qui s'éteint, plus sombre joué doux, un trémolo lent et le chorus I. |
| 42 | **LUTE** | F6 keys | un luth électro sombre : une note pincée et sa quinte (les modes anciens), un claquement résonant, un phaser lent, un écho sombre. |
| 43 | **PAD** | F7 doux | attaque lente, filtre qui bouge, chorus façon Juno, delay. |
| 44 | **STRINGS** | F7 doux | ensemble de cordes : scies désaccordées, attaque lente, les deux chorus. |
| 45 | **DEEP PAD** | F7 doux | sombre et lent : deux scies et le sub, un filtre bas qui respire sur un LFO lent, longues attaque et relâche, les deux chorus. |
| 46 | **STRINGS 70** | F7 doux | l'orgue à cordes des années 70 : deux scies proches, une attaque douce, les deux chorus à fond (l'ensemble) et un phaser lent. |
| 47 | **CHOIR** | F7 doux | des scies désaccordées dans un passe-bande autour de la voix, un souffle lent, vibrato, les deux chorus : le chœur synthétique des breaks. |
| 48 | **SWEEP** | F7 doux | le pad à travers le phaser. |
| 49 | **FLUTE** | F7 doux | une flûte à bec dans une grotte : un triangle rond, du souffle, une attaque douce, vibrato, un long écho sombre. |
| 50 | **WHALE** | F7 doux | un son pur qui glisse pendant des secondes d'une note à l'autre, balancement lent, échos lointains. Jouer legato, grave. |
| 51 | **RISER** | F8 FX | bruit et scie, entendus tout de suite, filtre et hauteur (une octave) qui montent pendant environ 8 s tant que la note est tenue (4 mesures à 120 BPM), puis restent en haut. |
| 52 | **DOWNLIFTER** | F8 FX | l'inverse : ouvert et une octave plus haut, il descend et s'éteint en environ 8 s (tenu). |
| 53 | **NOISE** | F8 FX | du bruit blanc dans un passe-bas, tenu : K1 (cutoff) l'ouvre pour faire ta propre montée. |
| 54 | **ZAP** | F8 FX | la hauteur plonge de deux octaves en un éclair, un petit écho. |
| 55 | **LASER** | F8 FX | une plongée plus longue, le filtre qui chante en descendant, des échos qui le font voler. |
| 56 | **DUB SIREN** | F8 FX | la sirène dub : un carré qui monte et descend sur un LFO lent, dans un long écho. Tenir une note. |
| 57 | **SHAKER** | F8 FX | du bruit passe-haut qui pulse à la double croche (un LFO au tempo) : une boucle de charley à tenir. |
| 58 | **RAIN** | F8 FX | la pluie : un bruit clair dans un passe-bande, des gouttes par un niveau et un filtre aléatoires rapides ; plus aigu, plus fine. Le chorus l'élargit. |
| 59 | **THUNDER** | F8 FX | le tonnerre : du bruit dans un passe-bas fermé qui monte et gronde ; les notes graves font le boum (le sub), une note frappée fort claque. Tiens-la pour un long roulement. |
| 60 | **DRONE** | F9 sombre | un carré une octave plus bas sous une scie, un filtre qui respire sur une demi-minute. Tenir un accord. |
| 61 | **RUMBLE** | F9 sombre | le « rumble » techno sous la grosse caisse : un sub sombre et un peu de bruit, le filtre bas, un écho sombre qui se réinjecte. |
| 62 | **WIND** | F9 sombre | bruit filtré : les touches déplacent la bande, un LFO lent respire. |
| 63 | **HOLD** | F9 sombre | la cale d'un navire : craquements, la coque qui gémit, longs échos. |
| 64 | **CREAK** | F9 sombre | une porte ou une coque qui grince : une scie grave dans un passe-bande serré, découpée en grains, la hauteur qui ploie lentement ; lent ça gémit, fort ça craque. |
| 65 | **GRUNGE** | F9 sombre | scies désaccordées et sub, très saturées, phaser et bitcrusher. |
| 66 | **SCREECH** | F9 sombre | crissement métallique : un filtre au bord du sifflement, balayé et écrasé. |

Sur un son de synthé, les quatre boutons SOUND sont CUTOFF, RESO, ENV, FX (delay) ; SOUND EDIT (ARP + SEL) ouvre
tous les paramètres.

## Les touches de batterie

Sur une piste de batterie, chaque touche joue un instrument, et chaque octave répète les mêmes 12 touches. Deux
cartes, choisies avec **FX + touche blanche 15** (ORIGINAL) ou **FX + touche blanche 16** (GM), en relâchant FX
d'abord ; gardée tout de suite, même après extinction (sans SAVE). Aussi dans OPTION CONTROL : **HOME + touche blanche 7** (HOME
relâché d'abord).

Quelle que soit la carte, une touche envoie la **note General MIDI** de son instrument (une grosse caisse = 36, un
charley fermé = 42) à la boucle, au MIDI OUT et à l'ordinateur : les Drum Racks d'Ableton et le FPC de FL Studio
jouent les bons instruments sans rien régler.

**ORIGINAL**, faite pour jouer : les toms vont de l'aigu au grave de gauche à droite, comme une batterie vue du
tabouret ; chaque touche ré# et sol# joue le son choisi pour elle dans OPTION CONTROL (PERC 1–4 sur le FM-1 : Sol#3, Ré#4,
Sol#4, Ré#5 ; PERC 1–6 sur le SMK-37 : de Ré#3 à Sol#5) : COWBELL, CLAP, TRIANGLE, RIM, PEDAL HAT, BELL HIGH, BELL LOW
(deux cloches agogo au-dessus de la cowbell), TRI MUTE (un triangle tenu à la main), TAMBOURINE, CLAVES. Par défaut
chaque ré# une COWBELL, chaque sol# un TRIANGLE ; EDIT sur une ligne remet sa valeur. Plusieurs cloches et
triangles peuvent être sur le clavier en même temps.

![La carte ORIGINAL : do grosse caisse, do# rimshot, ré caisse claire, ré# cowbell (au choix), mi caisse claire 2, fa tom aigu, fa# charley fermé, sol tom moyen, sol# triangle (au choix), la tom grave, la# charley ouvert, si tom basse](../img/drum-keys-original-fr.svg "ORIGINAL")

**GM**, la carte des ordinateurs : les notes 36 à 47 du General MIDI, à chaque octave.

![La carte GM : do grosse caisse, do# rim, ré caisse claire, ré# clap, mi caisse claire 2, fa tom basse, fa# charley fermé, sol tom basse aigu, sol# charley au pied, la tom grave, la# charley ouvert, si tom médium](../img/drum-keys-gm-fr.svg "GM")

Les voyants : les grosses caisses et le charley ouvert clignotent toutes les demi-secondes, les caisses claires et le
charley fermé sont allumés (sur le SMK-37, dont les touches n'ont pas de voyant, l'écran les montre tant qu'un bouton
de couche est tenu).

En MIDI IN, la batterie suit la carte General MIDI, quelle que soit la carte des touches : 35 / 36 grosse caisse,
37 rim, 38 / 40 caisse claire, 39 clap, 41 / 43 tom basse, 45 tom grave, 47 / 48 tom moyen, 50 tom aigu, 42 / 44 / 54
charley fermé, 46 et les cymbales (49, 51, 52, 53, 55, 57, 59) charley ouvert, 56 cowbell, 75 rim (claves), 80 / 81
triangle ; une note que le GM ne nomme pas joue comme sa place dans 36..47. Les six toms GM jouent sur quatre voix,
chacun à sa hauteur. La vélocité règle la force. Sur une piste de batterie, les quatre boutons SOUND sont TUNE,
DECAY, CUTOFF et DRIVE pour tout le kit. Sur le SMK-37, les pads en mode PLAY jouent les notes GM 36 à 51, comme les
boîtes à rythmes. Le script des images : `scripts/make-drum-keys.py`.
