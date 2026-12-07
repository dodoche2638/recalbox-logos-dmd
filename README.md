# Logos de jeux pour Recalbox

31 420 GIF de 128 × 32 pixels pour afficheur DMD répartis entre 42 systèmes. Ouvre un système pour parcourir ses logos. Les fichiers portent les noms des ROM correspondantes.

Au-delà de 2 000 logos, les GIF sont rangés par initiale du nom de ROM. Les noms commençant par un chiffre sont dans `0-9`. Les lettres regroupant plus de 1 000 logos sont subdivisées selon le deuxième caractère.

Chaque dossier système contient aussi la liste des jeux sans logo dans `Jeux_manquants.txt`.

[Télécharger le pack complet](https://github.com/dodoche2638/recalbox-logos-dmd/archive/refs/heads/main.zip)

## 🤝 Contribuer au projet

Tu utilises Recalbox ? Aide-nous à compléter les collections de logos DMD **128 × 32 pixels**, en partageant tes listes de jeux, même pour les systèmes déjà traités.

[![Partager ma gamelist Recalbox](https://img.shields.io/badge/Partager%20ma%20gamelist%20Recalbox-238636?style=for-the-badge&logo=github&logoColor=white)](https://github.com/dodoche2638/recalbox-logos-dmd/issues/new?template=gamelist.yml)

**Comment participer ?**

1. Récupère le fichier `gamelist.xml` dans `share/roms/nom_du_systeme/` sur ton Recalbox.
2. Compresse-le en ZIP, sans modifier les noms de ROM, les titres, les CRC32 ou les chemins des logos présents.
3. Ouvre le [formulaire de contribution](https://github.com/dodoche2638/recalbox-logos-dmd/issues/new?template=gamelist.yml), indique le système et joins ton ZIP. Une contribution par système.
4. Si tu as des logos Wheels dont le partage est autorisé, tu peux aussi joindre une archive ZIP du dossier `media/wheels`, en précisant leur provenance et leurs droits.

Les CRC32 sont souhaitables mais pas obligatoires. Les contributions sont vérifiées avant intégration. **N'envoie aucune ROM, aucun BIOS ni aucune donnée personnelle : les issues sont publiques.**

[Voir les contributions reçues](https://github.com/dodoche2638/recalbox-logos-dmd/issues)

## Droits et crédits

Consulter [Droits et licences](DROITS_ET_LICENCES.md) et les fichiers de provenance par système. Les droits de redistribution ne sont pas tous établis. Voir aussi [l'audit partiel Pixelcade](PIXELCADE_A_VERIFIER.csv), qui recense les 277 références historiques Pixelcade retirées (3DO et PlayStation).

## Aperçu des logos de jeux

Chaque vignette montre des logos de jeux du système indiqué, agrandis pour voir leur rendu sur un afficheur DMD. Chaque GIF d’origine mesure **128 × 32 pixels**. Clique sur un aperçu pour ouvrir la collection correspondante.

| [FinalBurn Neo](roms/fbneo/) | [Commodore 64](roms/c64/) |
|---|---|
| [![Logos de jeux FinalBurn Neo](roms/fbneo/apercu.png)](roms/fbneo/) | [![Logos de jeux Commodore 64](roms/c64/apercu.png)](roms/c64/) |
| **[Sega Game Gear](roms/gamegear/)** | **[Nintendo GameCube](roms/gamecube/)** |
| [![Logos de jeux Game Gear](roms/gamegear/apercu.png)](roms/gamegear/) | [![Logos de jeux GameCube](roms/gamecube/apercu.png)](roms/gamecube/) |

## Tous les systèmes

**Avancement : 42 / 165 dossiers traités (25,45 %).**

**36 251** entrées dans les gamelists traitées · **31 420** logos créés · **4 831** logos manquants.

Références : [compatibilité officielle Recalbox](https://wiki.recalbox.com/en/hardware-compatibility/emulators-compatibility) et [identifiants officiels des thèmes](https://theme-studio.recalbox.com/doc?tout=1). Les identifiants de thème récents peuvent nécessiter une confirmation du chemin ROM et de la disponibilité selon la version. Les collections virtuelles ne sont pas ajoutées ; les ports restent regroupés sous `ports`.

Les dossiers non traités sont préparés pour recevoir des contributions ; ils ne contiennent pas encore de pack validé. Un dossier traité peut encore contenir des logos manquants. Les tirets indiquent que les données ne sont pas encore renseignées. Les totaux reprennent le tableau de suivi Excel ; ils incluent les entrées non jouables (BIOS, etc.) lorsqu'elles figurent dans les listes de manquants.

| Nom dans ROMs Recalbox | Nom console / système d'origine | Dossier traité | Nombre total de logos dans la gamelist | Nombre de logos créés | Nombre de logos manquants |
|---|---|---|---:|---:|---:|
| [`3do`](roms/3do/) | 3DO Interactive Multiplayer | ✅ Oui | 112 | 92 | [20](roms/3do/Jeux_manquants.txt) |
| [`64dd`](roms/64dd/) | Nintendo 64DD | ✅ Oui | 13 | 12 | [1](roms/64dd/Jeux_manquants.txt) |
| [`240ptestsuite`](roms/240ptestsuite/) | 240p Test Suite | ⬜ Non traité | — | — | — |
| [`aleck64`](roms/aleck64/) | SETA Aleck 64 | ✅ Oui | 14 | 14 | [0](roms/aleck64/Jeux_manquants.txt) |
| [`alice`](roms/alice/) | Matra Alice | ✅ Oui | 5 | 5 | [0](roms/alice/Jeux_manquants.txt) |
| [`amiga600`](roms/amiga600/) | Commodore Amiga 600 | ✅ Oui | 2993 | 2983 | [10](roms/amiga600/Jeux_manquants.txt) |
| [`amiga1200`](roms/amiga1200/) | Commodore Amiga 1200 | ✅ Oui | 324 | 314 | [10](roms/amiga1200/Jeux_manquants.txt) |
| [`amigacd32`](roms/amigacd32/) | Commodore Amiga CD32 | ✅ Oui | 144 | 143 | [1](roms/amigacd32/Jeux_manquants.txt) |
| [`amigacdtv`](roms/amigacdtv/) | Commodore CDTV | ✅ Oui | 67 | 25 | [42](roms/amigacdtv/Jeux_manquants.txt) |
| [`amstradcpc`](roms/amstradcpc/) | Amstrad CPC | ✅ Oui | 132 | 132 | [0](roms/amstradcpc/Jeux_manquants.txt) |
| [`apf`](roms/apf/) | APF MP-1000 | ✅ Oui | 12 | 5 | [7](roms/apf/Jeux_manquants.txt) |
| [`apple2`](roms/apple2/) | Apple II | ✅ Oui | 897 | 807 | [90](roms/apple2/Jeux_manquants.txt) |
| [`apple2gs`](roms/apple2gs/) | Apple IIGS | ⬜ Non traité | — | — | — |
| [`arcadia2001`](roms/arcadia2001/) | Emerson Arcadia 2001 | ✅ Oui | 73 | 73 | [0](roms/arcadia2001/Jeux_manquants.txt) |
| [`archimedes`](roms/archimedes/) | Acorn Archimedes | ✅ Oui | 139 | 130 | [9](roms/archimedes/Jeux_manquants.txt) |
| [`arduboy`](roms/arduboy/) | Arduboy | ✅ Oui | 302 | 300 | [2](roms/arduboy/Jeux_manquants.txt) |
| [`atari800`](roms/atari800/) | Atari 8-bit / 800 | ✅ Oui | 138 | 116 | [22](roms/atari800/Jeux_manquants.txt) |
| [`atari2600`](roms/atari2600/) | Atari 2600 | ✅ Oui | 473 | 465 | [8](roms/atari2600/Jeux_manquants.txt) |
| [`atari5200`](roms/atari5200/) | Atari 5200 | ✅ Oui | 127 | 115 | [12](roms/atari5200/Jeux_manquants.txt) |
| [`atari7800`](roms/atari7800/) | Atari 7800 | ✅ Oui | 116 | 114 | [2](roms/atari7800/Jeux_manquants.txt) |
| [`atarist`](roms/atarist/) | Atari ST | ✅ Oui | 2116 | 1799 | [317](roms/atarist/Jeux_manquants.txt) |
| [`atomiswave`](roms/atomiswave/) | Sammy Atomiswave | ✅ Oui | 28 | 28 | [0](roms/atomiswave/Jeux_manquants.txt) |
| [`bbcmicro`](roms/bbcmicro/) | Acorn BBC Micro | ✅ Oui | 4764 | 2639 | [2125](roms/bbcmicro/Jeux_manquants.txt) |
| [`bennugd`](roms/bennugd/) | BennuGD | ✅ Oui | 14 | 2 | [12](roms/bennugd/Jeux_manquants.txt) |
| [`bk`](roms/bk/) | Elektronika BK | ⬜ Non traité | — | — | — |
| [`c64`](roms/c64/) | Commodore 64 | ✅ Oui | 2231 | 2169 | [62](roms/c64/Jeux_manquants.txt) |
| [`cassettevision`](roms/cassettevision/) | Epoch Cassette Vision | ⬜ Non traité | — | — | — |
| [`cdi`](roms/cdi/) | Philips CD-i | ✅ Oui | 142 | 134 | [8](roms/cdi/Jeux_manquants.txt) |
| [`channelf`](roms/channelf/) | Fairchild Channel F | ✅ Oui | 34 | 34 | [0](roms/channelf/Jeux_manquants.txt) |
| [`colecovision`](roms/colecovision/) | ColecoVision | ✅ Oui | 189 | 169 | [20](roms/colecovision/Jeux_manquants.txt) |
| [`creativision`](roms/creativision/) | VTech CreatiVision | ✅ Oui | 17 | 16 | [1](roms/creativision/Jeux_manquants.txt) |
| [`daphne`](roms/daphne/) | Arcade LaserDisc (Daphne) | ✅ Oui | 19 | 19 | [0](roms/daphne/Jeux_manquants.txt) |
| [`dice`](roms/dice/) | Arcade à logique discrète (DICE) | ✅ Oui | 10 | 10 | [0](roms/dice/Jeux_manquants.txt) |
| [`dos`](roms/dos/) | PC MS-DOS | ⬜ Non traité | — | — | — |
| [`dragon`](roms/dragon/) | Dragon 32 / 64 | ✅ Oui | 536 | 293 | [243](roms/dragon/Jeux_manquants.txt) |
| [`dreamcast`](roms/dreamcast/) | Sega Dreamcast | ✅ Oui | 361 | 361 | [0](roms/dreamcast/Jeux_manquants.txt) |
| [`easyrpg`](roms/easyrpg/) | EasyRPG | ⬜ Non traité | — | — | — |
| [`enterprise`](roms/enterprise/) | Enterprise 64 / 128 | ✅ Oui | 1146 | 708 | [438](roms/enterprise/Jeux_manquants.txt) |
| [`exl100`](roms/exl100/) | Exelvision EXL 100 | ✅ Oui | 83 | 42 | [41](roms/exl100/Jeux_manquants.txt) |
| [`fbneo`](roms/fbneo/) | FinalBurn Neo (arcade) | ✅ Oui | 16263 | 15476 | [787](roms/fbneo/Jeux_manquants.txt) |
| [`fds`](roms/fds/) | Nintendo Famicom Disk System | ✅ Oui | 238 | 233 | [5](roms/fds/Jeux_manquants.txt) |
| [`fm7`](roms/fm7/) | Fujitsu FM-7 | ✅ Oui | 630 | 363 | [267](roms/fm7/Jeux_manquants.txt) |
| [`fmtowns`](roms/fmtowns/) | Fujitsu FM Towns | ✅ Oui | 19 | 11 | [8](roms/fmtowns/Jeux_manquants.txt) |
| [`gamate`](roms/gamate/) | Bit Corporation Gamate | ✅ Oui | 60 | 58 | [2](roms/gamate/Jeux_manquants.txt) |
| [`game.com`](roms/game.com/) | Tiger Game.com | ⬜ Non traité | — | — | — |
| [`gamecube`](roms/gamecube/) | Nintendo GameCube | ✅ Oui | 682 | 682 | [0](roms/gamecube/Jeux_manquants.txt) |
| [`gamegear`](roms/gamegear/) | Sega Game Gear | ✅ Oui | 277 | 277 | [0](roms/gamegear/Jeux_manquants.txt) |
| [`gb`](roms/gb/) | Nintendo Game Boy | ⬜ Non traité | — | — | — |
| [`gba`](roms/gba/) | Nintendo Game Boy Advance | ⬜ Non traité | — | — | — |
| [`gbc`](roms/gbc/) | Nintendo Game Boy Color | ⬜ Non traité | — | — | — |
| [`godot`](roms/godot/) | Godot Engine | ⬜ Non traité | — | — | — |
| [`gp32`](roms/gp32/) | GamePark GP32 | ⬜ Non traité | — | — | — |
| [`gw`](roms/gw/) | Nintendo Game & Watch | ⬜ Non traité | — | — | — |
| [`gx4000`](roms/gx4000/) | Amstrad GX4000 | ⬜ Non traité | — | — | — |
| [`hikaru`](roms/hikaru/) | Sega Hikaru | ⬜ Non traité | — | — | — |
| [`hng64`](roms/hng64/) | SNK Hyper Neo Geo 64 | ⬜ Non traité | — | — | — |
| [`intellivision`](roms/intellivision/) | Mattel Intellivision | ⬜ Non traité | — | — | — |
| [`jaguar`](roms/jaguar/) | Atari Jaguar | ⬜ Non traité | — | — | — |
| [`jaguarcd`](roms/jaguarcd/) | Atari Jaguar CD | ⬜ Non traité | — | — | — |
| [`lindbergh`](roms/lindbergh/) | Sega Lindbergh | ⬜ Non traité | — | — | — |
| [`loopy`](roms/loopy/) | Casio Loopy | ⬜ Non traité | — | — | — |
| [`lowresnx`](roms/lowresnx/) | LowRes NX | ⬜ Non traité | — | — | — |
| [`lutro`](roms/lutro/) | Lutro | ⬜ Non traité | — | — | — |
| [`lynx`](roms/lynx/) | Atari Lynx | ⬜ Non traité | — | — | — |
| [`macintosh`](roms/macintosh/) | Apple Macintosh | ⬜ Non traité | — | — | — |
| [`mame`](roms/mame/) | MAME (arcade) | ⬜ Non traité | — | — | — |
| [`marty`](roms/marty/) | Fujitsu FM Towns Marty | ⬜ Non traité | — | — | — |
| [`mastersystem`](roms/mastersystem/) | Sega Master System | ⬜ Non traité | — | — | — |
| [`megadrive`](roms/megadrive/) | Sega Mega Drive | ⬜ Non traité | — | — | — |
| [`megaduck`](roms/megaduck/) | Mega Duck / Cougar Boy | ⬜ Non traité | — | — | — |
| [`model1`](roms/model1/) | Sega Model 1 | ⬜ Non traité | — | — | — |
| [`model2`](roms/model2/) | Sega Model 2 | ⬜ Non traité | — | — | — |
| [`model3`](roms/model3/) | Sega Model 3 | ⬜ Non traité | — | — | — |
| [`moonlight`](roms/moonlight/) | Moonlight Game Streaming | ⬜ Non traité | — | — | — |
| [`msx1`](roms/msx1/) | MSX | ⬜ Non traité | — | — | — |
| [`msx2`](roms/msx2/) | MSX2 | ⬜ Non traité | — | — | — |
| [`msxturbor`](roms/msxturbor/) | MSX turbo R | ⬜ Non traité | — | — | — |
| [`mugen`](roms/mugen/) | M.U.G.E.N | ⬜ Non traité | — | — | — |
| [`multivision`](roms/multivision/) | Othello Multivision | ⬜ Non traité | — | — | — |
| [`myvision`](roms/myvision/) | Nichibutsu My Vision | ⬜ Non traité | — | — | — |
| [`n64`](roms/n64/) | Nintendo 64 | ⬜ Non traité | — | — | — |
| [`namcoes3`](roms/namcoes3/) | Namco System ES3 | ⬜ Non traité | — | — | — |
| [`namcos10`](roms/namcos10/) | Namco System 10 | ⬜ Non traité | — | — | — |
| [`namcos11`](roms/namcos11/) | Namco System 11 | ⬜ Non traité | — | — | — |
| [`namcos12`](roms/namcos12/) | Namco System 12 | ⬜ Non traité | — | — | — |
| [`namcos22`](roms/namcos22/) | Namco System 22 | ⬜ Non traité | — | — | — |
| [`namcos23`](roms/namcos23/) | Namco System 23 | ⬜ Non traité | — | — | — |
| [`naomi`](roms/naomi/) | Sega NAOMI | ⬜ Non traité | — | — | — |
| [`naomi2`](roms/naomi2/) | Sega NAOMI 2 | ⬜ Non traité | — | — | — |
| [`naomigd`](roms/naomigd/) | Sega NAOMI GD-ROM | ⬜ Non traité | — | — | — |
| [`nds`](roms/nds/) | Nintendo DS | ⬜ Non traité | — | — | — |
| [`neogeo`](roms/neogeo/) | SNK Neo Geo AES / MVS | ⬜ Non traité | — | — | — |
| [`neogeocd`](roms/neogeocd/) | SNK Neo Geo CD | ⬜ Non traité | — | — | — |
| [`nesica`](roms/nesica/) | Taito NESiCAxLive | ⬜ Non traité | — | — | — |
| [`nes`](roms/nes/) | Nintendo Entertainment System | ⬜ Non traité | — | — | — |
| [`n-gage`](roms/n-gage/) | Nokia N-Gage | ⬜ Non traité | — | — | — |
| [`ngp`](roms/ngp/) | SNK Neo Geo Pocket | ⬜ Non traité | — | — | — |
| [`ngpc`](roms/ngpc/) | SNK Neo Geo Pocket Color | ⬜ Non traité | — | — | — |
| [`o2em`](roms/o2em/) | Magnavox Odyssey² / Philips Videopac | ⬜ Non traité | — | — | — |
| [`openbor`](roms/openbor/) | OpenBOR | ⬜ Non traité | — | — | — |
| [`oricatmos`](roms/oricatmos/) | Oric-1 / Oric Atmos | ⬜ Non traité | — | — | — |
| [`p2000t`](roms/p2000t/) | Philips P2000T | ⬜ Non traité | — | — | — |
| [`palm`](roms/palm/) | Palm OS | ⬜ Non traité | — | — | — |
| [`pc6001`](roms/pc6001/) | NEC PC-6001 | ⬜ Non traité | — | — | — |
| [`pc66`](roms/pc66/) | NEC PC-6600 | ⬜ Non traité | — | — | — |
| [`pc88`](roms/pc88/) | NEC PC-8800 | ⬜ Non traité | — | — | — |
| [`pc98`](roms/pc98/) | NEC PC-9800 | ⬜ Non traité | — | — | — |
| [`pcengine`](roms/pcengine/) | NEC PC Engine / TurboGrafx-16 | ⬜ Non traité | — | — | — |
| [`pcenginecd`](roms/pcenginecd/) | NEC PC Engine CD-ROM² | ⬜ Non traité | — | — | — |
| [`pcfx`](roms/pcfx/) | NEC PC-FX | ⬜ Non traité | — | — | — |
| [`pcv2`](roms/pcv2/) | Benesse Pocket Challenge v2 | ⬜ Non traité | — | — | — |
| [`pico`](roms/pico/) | Sega Pico | ⬜ Non traité | — | — | — |
| [`pico8`](roms/pico8/) | PICO-8 | ⬜ Non traité | — | — | — |
| [`pokemini`](roms/pokemini/) | Nintendo Pokémon Mini | ⬜ Non traité | — | — | — |
| [`ports`](roms/ports/) | Ports de jeux | ⬜ Non traité | — | — | — |
| [`ps2`](roms/ps2/) | Sony PlayStation 2 | ⬜ Non traité | — | — | — |
| [`psp`](roms/psp/) | Sony PlayStation Portable | ⬜ Non traité | — | — | — |
| [`psx`](roms/psx/) | Sony PlayStation | ✅ Oui | 276 | 17 | [259](roms/psx/Jeux_manquants.txt) |
| [`pv1000`](roms/pv1000/) | Casio PV-1000 | ⬜ Non traité | — | — | — |
| [`pyuuta`](roms/pyuuta/) | Tomy Pyūta | ⬜ Non traité | — | — | — |
| [`samcoupe`](roms/samcoupe/) | MGT SAM Coupé | ⬜ Non traité | — | — | — |
| [`satellaview`](roms/satellaview/) | Nintendo Satellaview | ⬜ Non traité | — | — | — |
| [`saturn`](roms/saturn/) | Sega Saturn | ⬜ Non traité | — | — | — |
| [`scummvm`](roms/scummvm/) | ScummVM | ⬜ Non traité | — | — | — |
| [`scv`](roms/scv/) | Epoch Super Cassette Vision | ✅ Oui | 35 | 35 | [0](roms/scv/Jeux_manquants.txt) |
| [`sega32x`](roms/sega32x/) | Sega 32X | ⬜ Non traité | — | — | — |
| [`segacd`](roms/segacd/) | Sega Mega-CD / Sega CD | ⬜ Non traité | — | — | — |
| [`segaring`](roms/segaring/) | Sega RingEdge / RingWide | ⬜ Non traité | — | — | — |
| [`sg1000`](roms/sg1000/) | Sega SG-1000 | ⬜ Non traité | — | — | — |
| [`sharpmz`](roms/sharpmz/) | Sharp MZ | ⬜ Non traité | — | — | — |
| [`snes`](roms/snes/) | Super Nintendo (SNES) | ⬜ Non traité | — | — | — |
| [`solarus`](roms/solarus/) | Solarus | ⬜ Non traité | — | — | — |
| [`sordm5`](roms/sordm5/) | Sord M5 | ⬜ Non traité | — | — | — |
| [`spectravideo`](roms/spectravideo/) | Spectravideo SVI | ⬜ Non traité | — | — | — |
| [`stv`](roms/stv/) | Sega ST-V | ⬜ Non traité | — | — | — |
| [`sufami`](roms/sufami/) | Bandai Sufami Turbo | ⬜ Non traité | — | — | — |
| [`superacan`](roms/superacan/) | Funtech Super A'Can | ⬜ Non traité | — | — | — |
| [`supergrafx`](roms/supergrafx/) | NEC SuperGrafx | ⬜ Non traité | — | — | — |
| [`supervision`](roms/supervision/) | Watara Supervision | ⬜ Non traité | — | — | — |
| [`taitotypex`](roms/taitotypex/) | Taito Type X | ⬜ Non traité | — | — | — |
| [`thomson`](roms/thomson/) | Thomson MO / TO | ⬜ Non traité | — | — | — |
| [`ti994a`](roms/ti994a/) | Texas Instruments TI-99/4A | ⬜ Non traité | — | — | — |
| [`tic80`](roms/tic80/) | TIC-80 | ⬜ Non traité | — | — | — |
| [`trs80coco`](roms/trs80coco/) | Tandy TRS-80 Color Computer | ⬜ Non traité | — | — | — |
| [`uzebox`](roms/uzebox/) | Uzebox | ⬜ Non traité | — | — | — |
| [`vc4000`](roms/vc4000/) | Interton VC 4000 | ⬜ Non traité | — | — | — |
| [`vectrex`](roms/vectrex/) | GCE Vectrex | ⬜ Non traité | — | — | — |
| [`vg5000`](roms/vg5000/) | Philips VG5000 | ⬜ Non traité | — | — | — |
| [`vic20`](roms/vic20/) | Commodore VIC-20 | ⬜ Non traité | — | — | — |
| [`videopacplus`](roms/videopacplus/) | Philips Videopac+ | ⬜ Non traité | — | — | — |
| [`vircon32`](roms/vircon32/) | Vircon32 | ⬜ Non traité | — | — | — |
| [`virtualboy`](roms/virtualboy/) | Nintendo Virtual Boy | ⬜ Non traité | — | — | — |
| [`vpinball`](roms/vpinball/) | Visual Pinball | ⬜ Non traité | — | — | — |
| [`vsmile`](roms/vsmile/) | VTech V.Smile | ⬜ Non traité | — | — | — |
| [`wasm4`](roms/wasm4/) | WASM-4 | ⬜ Non traité | — | — | — |
| [`wii`](roms/wii/) | Nintendo Wii | ⬜ Non traité | — | — | — |
| [`win9x`](roms/win9x/) | Microsoft Windows 9x | ⬜ Non traité | — | — | — |
| [`wswan`](roms/wswan/) | Bandai WonderSwan | ⬜ Non traité | — | — | — |
| [`wswanc`](roms/wswanc/) | Bandai WonderSwan Color | ⬜ Non traité | — | — | — |
| [`xbox`](roms/xbox/) | Microsoft Xbox | ⬜ Non traité | — | — | — |
| [`x1`](roms/x1/) | Sharp X1 | ⬜ Non traité | — | — | — |
| [`x68000`](roms/x68000/) | Sharp X68000 | ⬜ Non traité | — | — | — |
| [`zmachine`](roms/zmachine/) | Z-machine (Infocom) | ⬜ Non traité | — | — | — |
| [`zx81`](roms/zx81/) | Sinclair ZX81 | ⬜ Non traité | — | — | — |
| [`zxspectrum`](roms/zxspectrum/) | Sinclair ZX Spectrum | ⬜ Non traité | — | — | — |
| **TOTAL** | **165 systèmes** | **42 / 165** | **36251** | **31420** | **4831** |
