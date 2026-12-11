# 14 — Le simulateur web et le site du projet

## Essayer dans le navigateur

fm1-base compile **l'app FM-1 entière** — les mêmes `app.c`, `src/` et `core/` — en WebAssembly, avec une page qui
dessine l'écran, les touches et les boutons du FM-1 et joue le son par Web Audio. Souris, écran tactile et clavier
d'ordinateur fonctionnent.

- En ligne : <https://tom-rfid.github.io/OpenVALive_FM-1/emu/>
- Dans le dépôt : `prebuilt/web/emu/` (à servir, voir plus bas)

## Les sons de dev (le labo de sons)

L'émulateur joue les **sons de dev** du labo de sons de CORE (`va/tools/sound_lab`) : des sons d'usine changés dans
le labo, joués **sans nouveau firmware**. Le labo les envoie en direct quand les deux pages viennent du même site et
sont ouvertes dans le même navigateur ; sinon, le labo les enregistre en `.json` et le bouton **Dev sounds** de
l'émulateur le charge. **Forget dev sounds** revient aux sons d'usine.

C'est compilé **seulement pour l'émulateur** (`fm1.toml` : `web_cflags = ["-DOLS_DEV_SOUNDS"]`) : le firmware du FM-1
n'en a rien. Les fichiers : `targets/fm1/web.c` (les exports), `targets/fm1/web/emu/app.js` et `app_worklet.js` (la
page et le worklet). Le détail : `va/docs/_FR/24-labo-de-sons.md` (s'en servir) et
`va/docs/_FR/25-labo-de-sons-interieur.md` (comment c'est fait).

## Le site

La CI construit un site complet avec `tools/make_site.py` de fm1-base :

| Chemin | Quoi |
|---|---|
| `/` | la page d'accueil, `index.html` (EN) et `fr.html` (FR) : faite à la main comme le site du SMK-37 et poussée sur `gh-pages` ; la CI les garde (`targets/fm1/site/landing.md` ne remplit qu'un site vide) |
| `/emu/` | l'émulateur |
| `/emu-kids/` | l'émulateur Kids, pour le labo de sons de CORE (<https://tom-rfid.github.io/OpenVALive_CORE/lab/>), qui envoie ses sons de dev à `/emu/` et `/emu-kids/` |
| `/install/` | l'**installateur web** : flashe le FM-1 depuis Chrome ou Edge par Web MIDI, sans Python |
| `/manual/` | le manuel (`targets/fm1/docs/MANUAL.md` et ses captures) |
| `/firmware/` | le paquet `.fwsc` |

Il est poussé sur la branche `gh-pages` à chaque push sur `main` et à chaque tag. **Réglage à faire une fois**
sur le dépôt : Settings → Pages → Build and deployment → Branch : `gh-pages` / root.

## Le lancer en local

Les pages WebAssembly doivent être servies en HTTP (pas ouvertes comme fichiers) :

```bash
cd prebuilt/web
python3 -m http.server 8000
# ouvrir http://localhost:8000/emu/   (et /install/ pour flasher depuis cette page)
```

## Le construire soi-même

Il faut emscripten (la CI utilise 3.1.74 ; le paquet Ubuntu 3.1.6 est trop ancien pour fm1-base) :

```bash
python3 ~/fm1-base/tools/build.py targets/fm1 --web               # -> targets/fm1/build/emu/
python3 ~/fm1-base/tools/build.py targets/fm1 --release 0.1.0     # un paquet de release pour l'installateur
python3 ~/fm1-base/tools/make_site.py targets/fm1 targets/fm1/build/openvalive-0.2.0.fwsc 0.2.0 build/site
```

## Les captures d'écran

Les captures de la doc viennent du simulateur fm1-base, scriptées par `targets/fm1/tests/screens.txt` :

```bash
targets/fm1/build/host/openvalive_host targets/fm1/tests/screens.txt targets/fm1/docs/img
```
On change l'interface, on relance, et les images du manuel suivent. (Le simulateur affiche CPU 0 % : seul
l'appareil le mesure.)
