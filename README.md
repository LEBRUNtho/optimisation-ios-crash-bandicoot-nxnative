# iOS controls for Crash Bandicoot N. Sane Trilogy and Crash Team Racing (nxnative)

[English](#english) | [Français](#français)

## English

Touch controllers and picture settings made to play two Switch games on iPhone, iPhone Duo (foldable) and iPad with the free tool [nxnative](https://github.com/seedds/nxnative) (MIT licence):

- *Crash Bandicoot N. Sane Trilogy* 1.0.0 (`0100D1B006744000`)
- *Crash Team Racing Nitro-Fueled* 1.0.15 (`0100F9F00C696000`)

> **Good to know.** This is personal work, written for these versions of the games and for one fixed commit of nxnative. It is shared as is, with no follow-up and no warranty. Questions about nxnative itself should go to the nxnative project.

| Trilogy, Duo folded | CTR, Duo folded |
|---|---|
| ![Trilogy](captures/trilogy-duo-plie-simulateur.jpg) | ![CTR](captures/ctr-duo-plie-simulateur.jpg) |

| CTR, iPhone Pro Max | CTR, iPad in portrait |
|---|---|
| ![Pro Max](captures/ctr-iphone-pro-max-simulateur.jpg) | ![iPad](captures/ctr-ipad-portrait-simulateur.jpg) |

Simulator screenshots, over a still image of each game. Labels are in French when the game runs in French and in English otherwise.

### N. Sane Trilogy

- Slide, Jump and Spin sit in an arc: the thumb **rolls** from one to the next without lifting, for slide, jump, spin chains.
- Holding Spin repeats the press (Crash Bandicoot: Warped).
- Run locks with a tap.
- Optional « Long jump » key (slide, then jump), hidden at first, in the gear menu.

### Crash Team Racing

- **The gas holds itself** once the race runs. It lets go while braking, in pause and in menus. A tap on Gas releases it, another takes it again. Before the start it is yours, for the start boost.
- **Drift and turbo with one thumb**: hold Drift, slide up for the turbo, then down or up again for the next ones. The key turns green and the phone taps when the gauge is ready.
- **Item**: tap to use it, slide up to throw ahead, down to throw behind.

The game's code tells the keys what the kart is doing (`player_kart` in the profile's `patches.py`); it changes nothing in the race.

### Picture

On screens taller than 16:9, both games render in the screen's shape instead of showing bars.

### Test status

| | What was tried |
|---|---|
| Real iPhone | both games run and are playable in a personal build with these controls; no measurements were taken |
| Mac | both games at 60 FPS target, menus and play, with the profiles of this repository for CTR |
| Simulator | controller layout on iPhone Duo folded, 18 Pro Max and iPad; 15 controller tests |

### Known issues

- CTR on tall screens: cutscenes keep brown bars above and below, and the « skip » prompt is cut on the right.
- The 2D interface is stretched in height on tall screens.
- Jet ski and submarine levels (Trilogy) were hardly tried.
- Some keys cover part of CTR's map and gauge.

### Applying and building

All patches apply on nxnative at commit `65ef5cb16aa5af62aba037b9ef60fc76c6ad91eb`, in order. You need a Mac with Xcode, what nxnative needs (see its documentation), and your own legal copy of each game with its keys.

```sh
git clone https://github.com/seedds/nxnative && cd nxnative
git checkout 65ef5cb16aa5af62aba037b9ef60fc76c6ad91eb
for p in <this repo>/patchs/amont/00-*.patch <this repo>/patchs/0[1-4]-*.patch; do
  git apply --check "$p" && git apply "$p" || break
done
cp -R <this repo>/profil/. dm/games/
python3 scripts/build_ipa_from_nsp.py <folder with the game> -k <prod.keys> \
  --romfs separate --bundle-id com.example.crash -l en-US -o <out.ipa>
```

`--romfs separate` keeps the game data (5.6 GB for Trilogy, 10.4 GB for CTR) outside the app; copy it once with the Finder. Signing is up to you.

| Patch | Subject |
|---|---|
| `amont/00-lecteur-iga-v12` | reads the shader archives of N. Sane Trilogy; offered to nxnative separately |
| `01-hote-image-et-kart` | picture shape, state of the kart, chained test inputs |
| `02-menus-en-francais` | launcher and settings in French |
| `03-manettes-crash` | the two controllers |
| `04-banc-simulateur` | simulator test bench |

### What this repository does not contain

No game file, no key, no app, no save. The games' own logos and licence pages are left as they are.

### Licence

MIT, like nxnative, whose code these patches modify. See `LICENSE`. *Crash Bandicoot* and *Crash Team Racing* are trademarks of Activision. This repository has no link with Activision, Nintendo or the authors of nxnative.

## Français

**Contrôles iOS pour Crash Bandicoot N. Sane Trilogy et Crash Team Racing (nxnative)**

Manettes tactiles et réglages d'image faits pour jouer à deux jeux Switch sur iPhone, iPhone Duo (pliant) et iPad avec l'outil libre [nxnative](https://github.com/seedds/nxnative) (licence MIT) :

- *Crash Bandicoot N. Sane Trilogy* 1.0.0 (`0100D1B006744000`)
- *Crash Team Racing Nitro-Fueled* 1.0.15 (`0100F9F00C696000`)

> **À savoir.** C'est un travail personnel, écrit pour ces versions des jeux et pour un commit figé de nxnative. Il est partagé tel quel, sans suivi ni garantie. Les questions sur nxnative lui-même sont à poser au projet nxnative.

Les captures plus haut viennent du simulateur, sur une image fixe de chaque jeu. Les libellés sont en français quand le jeu est en français, en anglais sinon.

### N. Sane Trilogy

- Glissade, Saut et Tornade forment un arc : le pouce **roule** de l'une à l'autre sans se lever, pour enchaîner glissade, saut et tornade.
- Garder Tornade appuyée répète l'appui (Crash Bandicoot 3).
- Courir se verrouille d'un appui.
- Touche « Grand saut » en option (glissade puis saut), masquée au départ, dans le menu de la roue.

### Crash Team Racing

- **Le gaz se tient tout seul** dès que la course est lancée. Il se relâche au frein, en pause et dans les menus. Un appui bref sur Gaz le relâche, un autre le reprend. Avant le départ il est à toi, pour le turbo de départ.
- **Dérapage et turbo d'un seul pouce** : tenir Déraper, glisser vers le haut pour le turbo, puis vers le bas ou le haut pour les suivants. La touche devient verte et le téléphone vibre quand la jauge est prête.
- **Objet** : un appui l'utilise, glisser vers le haut le lance devant, vers le bas derrière.

Le code du jeu indique aux touches ce que fait le kart (`player_kart` dans le `patches.py` du profil) ; cela ne change rien à la course.

### Image

Sur les écrans plus hauts que 16:9, les deux jeux dessinent à la forme de l'écran, sans bandes.

### État des essais

| | Ce qui a été essayé |
|---|---|
| Vrai iPhone | les deux jeux tournent et sont jouables dans une version personnelle avec ces contrôles ; aucune mesure n'a été prise |
| Mac | les deux jeux avec 60 images par seconde visées, menus et parties, avec les profils de ce dépôt pour CTR |
| Simulateur | place des touches sur iPhone Duo plié, 18 Pro Max et iPad ; 15 tests de la manette |

### Défauts connus

- CTR sur les écrans hauts : les cinématiques gardent des bandes brunes en haut et en bas, et l'invite « passer » est coupée à droite.
- L'interface 2D est étirée en hauteur sur les écrans hauts.
- Les niveaux de jet-ski et de sous-marin (Trilogy) ont été à peine essayés.
- Quelques touches recouvrent une partie de la carte et de la jauge de CTR.

### Appliquer et construire

Tous les patchs s'appliquent dans l'ordre sur nxnative au commit `65ef5cb16aa5af62aba037b9ef60fc76c6ad91eb`. Les commandes sont dans la partie anglaise. Il faut un Mac avec Xcode, ce que demande nxnative, et sa propre copie légale de chaque jeu avec ses clés. Utiliser `-l fr` pour le jeu et les libellés en français. `--romfs separate` garde les données du jeu (5,6 Go pour Trilogy, 10,4 Go pour CTR) hors de l'app : on les copie une fois avec le Finder. La signature reste à ta charge.

| Patch | Sujet |
|---|---|
| `amont/00-lecteur-iga-v12` | lit les archives de shaders de N. Sane Trilogy ; proposé séparément à nxnative |
| `01-hote-image-et-kart` | forme de l'image, état du kart, enchaînements pour les tests |
| `02-menus-en-francais` | lanceur et réglages en français |
| `03-manettes-crash` | les deux manettes |
| `04-banc-simulateur` | banc d'essai au simulateur |

### Ce que ce dépôt ne contient pas

Aucun fichier de jeu, aucune clé, aucune app, aucune sauvegarde. Les logos et les pages de licence des jeux restent tels quels.

### Licence

MIT, comme nxnative, dont ces patchs modifient le code. Voir `LICENSE`. *Crash Bandicoot* et *Crash Team Racing* sont des marques d'Activision. Ce dépôt n'a aucun lien avec Activision, Nintendo ni les auteurs de nxnative.
