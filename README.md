# Logos de jeux pour Recalbox

## YODO Wheels Desktop 4.9.21 · Arcade Edition · Windows 64 bits

[![Télécharger YODO Wheels 4.9.21 pour Windows 64 bits](telecharger-yodo.svg)](https://github.com/dodoche2638/recalbox-logos-dmd/releases/download/v4.9.21/YODO_Wheels_4.9.21_Windows_x64.exe)

**Première installation** · [Télécharger YODO Wheels 4.9.21 pour Windows 64 bits (34,6 Mio)](https://github.com/dodoche2638/recalbox-logos-dmd/releases/download/v4.9.21/YODO_Wheels_4.9.21_Windows_x64.exe). Placez l’EXE dans un dossier vide accessible en écriture, puis lancez-le. Le programme contient les 164 catalogues et l’index de rapprochement. Aucun ZIP supplémentaire à installer.

<details>
<summary>Vérifier le fichier téléchargé (SHA-256)</summary>

`624fffd8720800245d7471b4714e6cff471097b3d699af1de9a758bd81968ebe`

</details>

**Mise à jour 4.9.21 pour les installations Bureau 4.8.x à 4.9.20** · Fermez YODO puis relancez votre EXE avec Internet. Acceptez la mise à jour proposée. Les catalogues et les collections restent en place.

- **4.9.21 · Ma gamelist** · Sega Chihiro et les systèmes supplémentaires possédant un gamelist.xml sont détectés sur le partage Recalbox. Après une première lecture, YODO contrôle la date de modification et la taille de chaque XML, sous-listes comprises. Il propose d’extraire les nouvelles wheels depuis le réseau et conserve les ajouts en attente. Pour forcer la relecture, utilisez Suivi → Actualiser toutes les gamelists réseau.
- **4.9.20 · Sous-gamelists** · Dans Suivi, actualisez toutes les gamelists réseau. Le filtre « Avec sous-listes » isole les systèmes concernés. Double-cliquez sur une ligne pour consulter les chemins. Sans XML, la liste est estimée à partir des dossiers et ZIP à la racine. Vérifiez le résultat avant la collecte.
- **4.9.19 · Sélections dans Qualité** · Un cadre cyan et un fond bleu-vert signalent les propositions cochées dans la grille et dans la comparaison.
- **4.9.18 · Atelier de retouche** · Dans **Qualité → Comparer** ou par clic droit sur une image dans **Jeux**, comparez six aperçus et ajustez les couleurs, la luminosité, le contraste, le contour et le recadrage. Vérifiez le rendu des ombres avant validation. L’atelier sauvegarde l’original dans `Sauvegardes_logos` et produit un PNG fixe. Les animations sont exclues.
- **4.9.17 · Propositions cochées** · Dans **Recherche dans d’autres systèmes**, un fond bleu-vert et un cadre cyan indiquent les propositions sélectionnées, y compris les présélections automatiques.
- **4.9.16 · Démarrage et Qualité** · Choisissez **Ma gamelist** ou **Catalogue** à chaque ouverture. Dans Qualité, vérifiez la proposition **Texte seul** avant validation. Elle cible les lettres sombres séparées du dessin en couleur. Les lettres fusionnées avec le dessin peuvent ne pas être détectées.
- **4.9.15 · Doublons dans les ZIP** · Pour les ROMs de même nom dans plusieurs formats, les logos identiques sont regroupés et les variantes conservées dans `Conflits`. Le fichier `Anomalies.csv` détaille les cas rencontrés.
- **4.9.14 · Export X68000** · Les noms avec un point juste avant l’extension sont conservés. Utilisez **ZIP seuls** pour actualiser les packs concernés.
- **4.9.13 · ZIP Gamelist** · Les logos prennent le nom de la ROM dans le champ `<path>` du XML, avec leur extension d’image. Par exemple, `1943j.zip` donne `1943j.gif` pour un GIF. Dans Collecte, choisissez vos gamelists réseau puis **ZIP seuls** pour actualiser les fichiers dans `Collections/ZIP_auto` sans relancer la recherche. Les homonymes conservent leurs sous-dossiers.
- **Correctif 4.9.12 · Fin de l’installation** · Si YODO affichait une erreur après 164 systèmes sur 164, relancez votre EXE et acceptez la mise à jour. YODO crée les listes d’ajouts manquantes pour les catalogues déjà complets et conserve les fichiers existants. Laissez la vérification se terminer sans supprimer le dossier Collections.
- **En 4.9.11 · Vues des catalogues** · Dans **Suivi → Vues des catalogues**, choisissez **Intégral**, **Principal** ou **Personnalisé**. Un clic droit sur un système permet de choisir une exception, de prévisualiser le nombre de fiches et d’exporter les correspondances ROM et CRC. La vue intégrale reste active par défaut. Les catégories et regroupements dépendent des indications disponibles dans les sources.
- **Catalogues et arcade** · 2 450 fiches ajoutées dans sept catalogues, dont 2 191 pour PICO-8. Les 30 DAT arcade Recalbox sont accessibles par clic droit sur les systèmes concernés. Choisissez la liste correspondant au cœur installé. Les anciennes références et les logos restent disponibles.
- **En 4.9.10 · File d’attente** · Dans **Suivi**, sélectionnez une ou plusieurs lignes avec Ctrl ou Maj. Un clic droit permet d’ajouter, de passer en priorité ou de retirer des systèmes. Cliquez sur **Lancer la file d’attente**. Les modifications restent possibles pendant la collecte, jusqu’à la phase finale. Les files Catalogue et Gamelists réseau sont enregistrées séparément selon le choix dans Collecte.
- **En 4.9.9 · Sélection des systèmes** · Dans **Collecte → Système actif**, choisissez un système, **Ma sélection personnalisée** ou **Tous les systèmes**. Le bouton **Modifier ma sélection** ouvre la liste des cibles. Les choix sont conservés sur le PC. En mode gamelist, seuls les systèmes disposant d’une liste chargée sont disponibles.
- **Rapproches** · Lancez la recherche sur plusieurs systèmes et consultez les propositions séparément dans **À vérifier**. L’ancien onglet **Étape 4** s’appelle désormais **Recherche dans d’autres systèmes**.
- **Aide → Historique des versions** · Retrouvez hors ligne les nouveautés des 31 versions documentées de la 4.7.6 à la 4.9.21. Certaines versions intermédiaires ne disposent pas de notes vérifiées.
- **En 4.9.8 · Collecte** · Une coche indique le choix actif. **Selon ma gamelist** relit les listes du partage Recalbox et limite la collecte à ces jeux. **Selon le catalogue officiel** utilise les références disponibles dans YODO, ajouts locaux compris.
- **Suivi du réseau** · Cliquez sur **Actualiser toutes les gamelists réseau** pour vérifier les fichiers et leurs dates de dernière lecture réussie. En cas de coupure, le dernier relevé est conservé. Une liste valide vide remet son compteur à zéro. **Synchroniser au démarrage** est désactivé par défaut. Cette lecture ne lance aucune recherche de logos.
- **En 4.9.7 · Suivi** · Comparez les **Fichiers listés**, les **Noms distincts** et les fiches du **Catalogue**. Le filtre **Fichiers > fiches** affiche les systèmes où la gamelist dépasse le catalogue. Double-cliquez sur une ligne pour comprendre l’écart. Une fiche peut correspondre à plusieurs disques. Les références peuvent aussi être incomplètes.
- **Amiga 600 et 1200** · Sur les 45 580 fiches communes, la vue du 600 en affiche 42 589 par défaut. Les éditions mixtes et les titres sans indication restent visibles. Cochez **Amiga 600 • Inclure les éditions AGA** dans **Suivi** pour retrouver la liste complète. Ce réglage est mémorisé et laisse les gamelists personnelles intactes.
- **Import et actualisation** · Un chemin de ROM répété compte une fois. Les sous-dossiers sont conservés lors de l’import XML. Réimportez le XML d’origine si un ancien import a perdu les sous-dossiers. Une liste réseau vide remet son compteur à zéro. En cas d’erreur de lecture, le dernier relevé est conservé. Les imports de packs distinguent mieux les variantes de même nom.
- **164 catalogues intégrés** · Les 380 642 références s’installent au premier lancement sans pack ZIP à ajouter. Ouvrez **Suivi** et choisissez **Catalogue** pour les consulter, même si vous avez déjà une gamelist. La mise en place conserve les titres locaux et les logos. Elle ne lance aucune recherche de logos.
- **Visual Pinball** · 2 696 identifiants de tables sont inclus. La liste est partielle et contient aussi des entrées Future Pinball. Pour **Moonlight**, utilisez la gamelist de votre PC.
- **Identification des ROM** · Tous les titres et les noms de ROM sont dans la mise à jour. Lors d’une mise à jour depuis une version antérieure, YODO récupère une fois l’index des CRC et tailles depuis GitHub et vérifie son intégrité. En cas de coupure, les listes restent utilisables. **Actualiser tous les catalogues** permet de récupérer le complément ultérieurement.
- **En 4.9.5 · Suivi** · Choisissez **Automatique** pour privilégier la gamelist non vide de chaque système ou sélectionnez **Gamelist** ou **Catalogue** pour suivre uniquement cette liste. Le choix reste mémorisé et s’applique aux exports CSV sans changer la collecte. Deux colonnes indiquent la source et la date du catalogue.
- **Actualiser tous les catalogues** · Ce bouton complète les listes de jeux sur demande, sans recherche de logos. Des sources sont configurées pour 164 systèmes, dont 62 nouvelles correspondances. Les références communautaires et les listes de [MAME](https://github.com/mamedev/mame/tree/master/hash) complètent les [DAT Libretro](https://github.com/libretro/libretro-database). Certaines listes sont partielles. Pour Moonlight, utilisez la gamelist de votre PC. **Actualiser** vérifie uniquement les changements locaux.
- **Importer un pack ZIP** · Cette option de **Suivi** reste disponible pour ajouter vos propres listes au format YODO. Les gamelists et les accès personnels ne font pas partie de la mise à jour.
- **En 4.9.4 · Infobulles** · Laissez la souris une demi-seconde sur un bouton, une case, une liste ou un champ pour afficher son rôle. L’aide explique les dix modes de recherche et précise quels jeux seront concernés par les sélections groupées. Dans **Suivi**, survolez un en-tête pour comprendre la colonne. Déplacez le pointeur hors de l’option pour fermer l’infobulle.
- **En 4.9.3 · Texte noir sur DMD** · En **mode 9 – Qualité**, YODO propose une version claire des logos sombres, y compris les titres en lettres fines. Les lettres noires sur fond transparent deviennent blanches. Sur un fond sombre intégré au logo, YODO inverse les traits quand il peut les distinguer du fond. Les aplats uniformes et les animations sont exclus de l’inversion.
- **Comparer avant de remplacer** · Cliquez sur **Inversions disponibles**, puis sur **Comparer** pour voir les deux rendus simulés sur un DMD 128 × 32. **Comparer +** permet de choisir entre l’inversion et un autre logo. Changer de proposition décoche le jeu. Cochez les résultats à conserver, puis cliquez sur **Remplacer la sélection** et confirmez. Les originaux sont sauvegardés dans `Sauvegardes_logos`.
- **Après Tout lancer** · Dans **Qualité**, cliquez sur **Proposer les inversions** pour traiter les résultats filtrés sans refaire la collecte ni utiliser de quota en ligne.
- **En 4.9.2 · Collecte** · Avec **Tout lancer**, YODO termine les recherches sur tous les systèmes avant une seule étape 4 commune. Le bilan s’ouvre sur **Collecte**. **Voir les propositions** permet de comparer et de valider les logos. Une étape 4 interrompue peut être relancée avec **Reprendre la file**. Les dix modes ont chacun une icône et les fenêtres de dialogue reprennent le thème Arcade.
- **Suivi sauvegardé** · Le premier calcul crée `Collections/Suivi_YODO.json`. Aux ouvertures suivantes, le dernier tableau s’affiche immédiatement. YODO vérifie les changements en arrière-plan et ne recalcule que les données concernées. **Tout recalculer** force une vérification complète.
- **Mode 10 · Logos empruntés** · Ce mode est **uniquement manuel**. Il est exclu de **Tout lancer** et de la reprise de file. Sélectionnez vos systèmes, cochez ScreenScraper ou LaunchBox, puis confirmez la recherche. Avec les deux sources, YODO essaie ScreenScraper en premier. Seuls les logos attribués depuis un autre système et dont la provenance reste vérifiable sont traités. Comparez les résultats avant de valider les remplacements. Les anciens fichiers sont sauvegardés.
- **En 4.9.1** · Le bandeau arcade occupe toute la largeur de la fenêtre. Dans **Jeux → Vue grille**, les **165 systèmes** ont chacun une illustration intégrée. Faites défiler la colonne de gauche ou cherchez un nom de système ou de dossier ROM. Le système actif est encadré en cyan. En mode réseau, les gamelists chargées apparaissent en premier. Cliquez sur **Revenir au catalogue** pour accéder aux systèmes hors réseau.
- **En 4.9.0 – Arcade Edition** · Interface sombre, accents cyan et ambre, bandeau arcade illustré, raccourcis consoles et grille de miniatures couleur. Dans **Jeux**, sélectionnez une miniature pour voir le logo original et son aperçu simulé DMD 128 × 32. **Vue liste** conserve la présentation précédente. Pendant la collecte, la liste dynamique reste disponible.
- **En 4.8.13** · L’onglet **Suivi** affiche un tableau local par système, avec état, gamelist, catalogue, logos présents et manquants, couvertures, derniers passages de recherche et dates ZIP. Tri par colonne, filtres, export CSV complet ou filtré et recalcul automatique à l’ouverture, sans scraping. Les listes indisponibles sont indiquées par un tiret.
- **En 4.8.12** · Dans **Collecte → ZIP seuls**, recréez les archives du système actif, des cibles cochées ou de tous les systèmes de la liste courante. YODO utilise les logos locaux sans relancer les recherches. **Ouvrir ZIP_auto** donne accès aux archives et à leur fichier de suivi.
- **Étape 4** · Les propositions du même groupe sont signalées par une étoile et placées en tête. Un seul visuel est précoché par ROM en privilégiant la même génération, puis la plus proche dans la même catégorie. Sans génération comparable, le choix reste manuel. Pour les micros et l’arcade, le regroupement repose sur la famille ou l’époque. Vérifiez les images avant de valider.
- **Mode 9 et Tout lancer** · Dans **Qualité**, comparez les logos suspects et les propositions locales. **Agrandir** permet de les examiner. **Chercher en ligne** complète les propositions sur demande. Cochez les choix à appliquer et validez pour sauvegarder les originaux dans `Sauvegardes_logos`.
- Dans **Collecte**, sélectionnez le système actif pour voir la dernière recherche et les 50 derniers passages dans **Activité**. Les anciens bilans de **Tout lancer** sont repris si le journal est disponible. Les recherches individuelles sont enregistrées à partir de la version 4.8.9.
- Si les accès ScreenScraper sont incomplets, **Tout lancer** et **Reprendre la file** proposent de continuer avec les autres sources, de configurer les accès ou d’annuler. Ce choix vaut pour la collecte en cours.
- Une fenêtre présente les nouveautés une seule fois après la mise à jour. Retrouvez-la dans **Réglages** puis **Nouveautés**.
- Les chemins Recalbox et PC sont conservés entre versions sous le même compte Windows. Dans **Réglages**, cochez séparément les accès développeur et le compte membre ScreenScraper à mémoriser, puis enregistrez. Windows chiffre ces accès. Les anciens mots de passe jamais enregistrés doivent être saisis une fois.
- Dans **Réglages**, consultez les versions, recherchez une mise à jour, lisez les nouveautés ou restaurez une version sauvegardée. Après une restauration, refusez la mise à jour au prochain démarrage pour conserver la version choisie.
- Dans **Jeux**, suivez les nouveaux logos pendant la collecte.
- **Tout lancer** analyse aussi `A_verifier` et les variantes locales avant ScreenScraper. Les associations ambiguës restent à vérifier.

[Télécharger la mise à jour Desktop 4.9.21](https://github.com/dodoche2638/recalbox-logos-dmd/raw/refs/heads/main/YODO_4.9.21_Desktop_Windows.zip) · Pour une installation manuelle, suivez la notice Installation.txt du ZIP. Cette mise à jour nécessite une installation Bureau avec Demarrage.py. Elle ne fonctionne pas sur la version 4.7.x.

## YODO Wheels 4.7.x · Ancienne édition

**[Télécharger YODO Wheels 4.7.6 pour Windows 64 bits](https://github.com/dodoche2638/recalbox-logos-dmd/archive/refs/heads/yodo-wheels-4.7.6.zip)** · [Guide de démarrage](https://github.com/dodoche2638/recalbox-logos-dmd/tree/yodo-wheels-4.7.6#readme)

**[Correctif 4.7.6 pour une édition publique 4.7.x déjà installée](https://github.com/dodoche2638/recalbox-logos-dmd/releases/download/v4.8.8/YODO_4.7.6_Correctif_GitHub.zip)** · Fermez YODO et sauvegardez `Collections`. Extrayez le correctif dans le dossier contenant `Lancer_V47.bat`, remplacez les deux fichiers du logiciel puis relancez-le. Vérifiez que le bandeau indique **4.7.6**.

**Première installation** · Extrayez le ZIP complet et ouvrez **Lancer_YODO.bat** pour récupérer les logos Wheel originaux. Utilisez vos gamelists Recalbox ou ajoutez vos listes dans **Catalogues DAT**. L’édition publique est fournie sans les catalogues privés. La conversion en GIF DMD se fait séparément.

**3DO** · [492 GIF 128 × 32](roms/3do/) · [100 originaux pour 420 GIF](roms/3do/3DO_Originaux_CultureJV.zip) · [Sources et licences](roms/3do/Sources.md).


**Atari ST — nouveaux logos :** [complément de 121 GIF (35 visuels distincts), ScreenScraper via Culture JV](roms/atarist/Atari_ST_Complement_CultureJV_128x32.zip) · [provenance et licence CC BY-NC-SA](roms/atarist/Attribution_CultureJV.md).
31 851 GIF de 128 × 32 pixels pour afficheur DMD répartis entre 42 systèmes. Ouvre un système pour parcourir ses logos. Les fichiers portent les noms des ROM correspondantes.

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

Consulter [Droits et licences](DROITS_ET_LICENCES.md) et les fichiers de provenance par système. Les droits de redistribution ne sont pas tous établis.

## Aperçu des logos de jeux

Chaque vignette montre des logos de jeux du système indiqué, agrandis pour voir leur rendu sur un afficheur DMD. Chaque GIF d’origine mesure **128 × 32 pixels**. Clique sur un aperçu pour ouvrir la collection correspondante.

| [FinalBurn Neo](roms/fbneo/) | [Commodore 64](roms/c64/) |
|---|---|
| [![Logos de jeux FinalBurn Neo](roms/fbneo/apercu.png)](roms/fbneo/) | [![Logos de jeux Commodore 64](roms/c64/apercu.png)](roms/c64/) |
| **[Sega Game Gear](roms/gamegear/)** | **[Nintendo GameCube](roms/gamecube/)** |
| [![Logos de jeux Game Gear](roms/gamegear/apercu.png)](roms/gamegear/) | [![Logos de jeux GameCube](roms/gamecube/apercu.png)](roms/gamecube/) |

## Tous les systèmes

[Consulter l’index des 165 systèmes (164 avec références)](Index_catalogues.csv) (entrées ROM, titres distincts et CRC32 uniques).

[Atari ST – complément DMD de 69 GIF et catalogue Atari Legend de 4 106 dumps](roms/atarist/#complément-pour-les-variantes-du-catalogue)

**Avancement : 42 / 165 dossiers traités (25,45 %).**

**36 251** entrées dans les gamelists traitées · **31 439** entrées avec logo · **4 812** logos manquants.

Références : [compatibilité officielle Recalbox](https://wiki.recalbox.com/en/hardware-compatibility/emulators-compatibility) et [identifiants officiels des thèmes](https://theme-studio.recalbox.com/doc?tout=1). Les identifiants de thème récents peuvent nécessiter une confirmation du chemin ROM et de la disponibilité selon la version. Les collections virtuelles ne sont pas ajoutées ; les ports restent regroupés sous `ports`.

**Catalogues de référence pour 164 des 165 systèmes** · Les données proviennent de Libretro Database, TOSEC, DAT Recalbox, MAME, TeknoParrot, Hypseus, sources communautaires et de l’export VPS fourni. Le tableau compte les fiches de référence, variantes incluses, ou les MasterID pour Visual Pinball. Les 21 listes signalées comme partielles n’ont pas de pourcentage de couverture catalogue. La ligne Amiga 600 reprend le filtre AGA par défaut de YODO Desktop 4.9.7. La couverture gamelist rapporte les GIF créés aux entrées de la gamelist. La couverture catalogue est un ratio indicatif sans rapprochement individuel. N.C. signifie non comparable. Moonlight dépend de la bibliothèque du PC. Les listes de référence sont intégrées à YODO Desktop. Les XML personnels et les ROM restent sur votre PC.

**Attribution des catalogues** · La compilation YODO reprend les titres, noms de ROM, CRC et tailles disponibles, avec dédoublonnage par système et compression. Merci aux contributeurs de [Libretro Database](https://github.com/libretro/libretro-database) et des [listes MAME](https://github.com/mamedev/mame/tree/master/hash) ([CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)). Les adaptations des données Libretro et les contributions de YODO à cette compilation sont diffusées sous [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Les tables de [Virtual Pinball Spreadsheet](https://virtualpinballspreadsheet.github.io/export) sont regroupées par MasterID. Les autres sources conservent leurs conditions respectives.

Les dossiers non traités sont préparés pour recevoir des contributions ; ils ne contiennent pas encore de pack validé. Un dossier traité peut encore contenir des logos manquants. Les tirets indiquent que les données ne sont pas encore renseignées. Les totaux reprennent le tableau de suivi Excel ; ils incluent les entrées non jouables (BIOS, etc.) lorsqu'elles figurent dans les listes de manquants.

Pour **[Alice](roms/alice/)**, le taux TOSEC compte les 32 entrées Jeux, hors 10 entrées de compilations. Les 39 noms distincts ont une source visuelle identifiée. Seuls les 5 GIF présents dans le dépôt sont comptabilisés.

Pour **Aleck 64**, les 26 GIF comprennent 24 logos sous deux conventions de nommage et 2 textes de dépannage exclus de la couverture. [No-Intro](roms/aleck64/Catalogue_NoIntro.csv) compte 12 entrées couvertes sur 14 dans chaque format.

Pour la **3DO**, les 492 GIF incluent 381 noms supplémentaires hors gamelist. La couverture catalogue est vérifiée par nom exact sur les 606 ensembles Redump. Les totaux de la gamelist comptent uniquement les entrées de la liste.

Les taux Redump et TOSEC comparent les noms exacts des GIF publiés aux ensembles de chaque catalogue. TOSEC couvre la catégorie Jeux. Pour la 64DD, la référence principale est No-Intro. S.O. signifie sans objet et un tiret indique un taux non renseigné.

| Nom dans ROMs Recalbox | Nom console / système d'origine | Dossier traité | Originaux | GIF 128 × 32 | Entrées gamelist | Entrées couvertes | Manquants | Titres référencés (catalogue) | Couverture gamelist | Couverture catalogue (indicative) | Couverture Redump | Couverture TOSEC |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [`3do`](roms/3do/) | 3DO Interactive Multiplayer | ✅ Oui | [100](roms/3do/3DO_Originaux_CultureJV.zip) | [492](roms/3do/) | 112 | 111 | [1](roms/3do/Jeux_manquants.txt) | 606 | 99,11 % | Voir Redump | [40,10 % (243/606)](roms/3do/Couverture_Redump.csv) | [35,95 % (165/459)](roms/3do/Couverture_TOSEC.csv) |
| [`64dd`](roms/64dd/) | Nintendo 64DD | ✅ Oui | [12](roms/64dd/64DD_Originaux.zip) | [31](roms/64dd/) | 13 | 13 | [0](roms/64dd/Jeux_manquants.txt) | 10 | 100 % | [100 % No-Intro](roms/64dd/Couverture_NoIntro.csv) | S.O. | [100 % (8/8)](roms/64dd/Couverture_TOSEC.csv) |
| [`240ptestsuite`](roms/240ptestsuite/) | 240p Test Suite | ⬜ Non traité | — | — | — | — | — | 12 (partiel) | — | N.C. | — | — |
| [`aleck64`](roms/aleck64/) | SETA Aleck 64 | ✅ Oui | [8](roms/aleck64/Aleck64_Originaux.zip) | [26](roms/aleck64/) | 14 | 12 | [2](roms/aleck64/Jeux_manquants.txt) | 12 | 85,71 % | [100 % (12/12)](roms/aleck64/Couverture_Recalbox.csv) | S.O. | — |
| [`alice`](roms/alice/) | Matra Alice | ✅ Oui | — | [5](roms/alice/) | 5 | 5 | [0](roms/alice/Jeux_manquants.txt) | 39 | 100,00 % | 12,82 % | S.O. | [15,63 % (5/32)](roms/alice/Couverture_TOSEC.csv) |
| [`amiga600`](roms/amiga600/) | Commodore Amiga 600 | ✅ Oui | — | [2983](roms/amiga600/) | 2993 | 2983 | [10](roms/amiga600/Jeux_manquants.txt) | 42589 | 99,67 % | 7,00 % | — | — |
| [`amiga1200`](roms/amiga1200/) | Commodore Amiga 1200 | ✅ Oui | — | [314](roms/amiga1200/) | 324 | 314 | [10](roms/amiga1200/Jeux_manquants.txt) | 45580 | 96,91 % | 0,69 % | — | — |
| [`amigacd32`](roms/amigacd32/) | Commodore Amiga CD32 | ✅ Oui | — | [143](roms/amigacd32/) | 144 | 143 | [1](roms/amigacd32/Jeux_manquants.txt) | 470 | 99,31 % | 30,43 % | — | — |
| [`amigacdtv`](roms/amigacdtv/) | Commodore CDTV | ✅ Oui | — | [25](roms/amigacdtv/) | 67 | 25 | [42](roms/amigacdtv/Jeux_manquants.txt) | 64 | 37,31 % | 39,06 % | — | — |
| [`amstradcpc`](roms/amstradcpc/) | Amstrad CPC | ✅ Oui | — | [132](roms/amstradcpc/) | 132 | 132 | [0](roms/amstradcpc/Jeux_manquants.txt) | 7189 | 100,00 % | 1,84 % | — | — |
| [`apf`](roms/apf/) | APF MP-1000 | ✅ Oui | — | [5](roms/apf/) | 12 | 5 | [7](roms/apf/Jeux_manquants.txt) | 100 | 41,67 % | 5,00 % | — | — |
| [`apple2`](roms/apple2/) | Apple II | ✅ Oui | — | [807](roms/apple2/) | 897 | 807 | [90](roms/apple2/Jeux_manquants.txt) | 8638 | 89,97 % | 9,34 % | — | — |
| [`apple2gs`](roms/apple2gs/) | Apple IIGS | ⬜ Non traité | — | — | — | — | — | 822 | — | 0,00 % | — | — |
| [`arcadia2001`](roms/arcadia2001/) | Emerson Arcadia 2001 | ✅ Oui | — | [73](roms/arcadia2001/) | 73 | 73 | [0](roms/arcadia2001/Jeux_manquants.txt) | 48 | 100,00 % | N.C. | — | — |
| [`archimedes`](roms/archimedes/) | Acorn Archimedes | ✅ Oui | — | [130](roms/archimedes/) | 139 | 130 | [9](roms/archimedes/Jeux_manquants.txt) | 355 | 93,53 % | 36,62 % | — | — |
| [`arduboy`](roms/arduboy/) | Arduboy | ✅ Oui | — | [300](roms/arduboy/) | 302 | 300 | [2](roms/arduboy/Jeux_manquants.txt) | 451 | 99,34 % | 66,52 % | — | — |
| [`atari800`](roms/atari800/) | Atari 8-bit / 800 | ✅ Oui | — | [116](roms/atari800/) | 138 | 116 | [22](roms/atari800/Jeux_manquants.txt) | 7175 | 84,06 % | 1,62 % | — | — |
| [`atari2600`](roms/atari2600/) | Atari 2600 | ✅ Oui | — | [465](roms/atari2600/) | 473 | 465 | [8](roms/atari2600/Jeux_manquants.txt) | 1684 | 98,31 % | 27,61 % | — | — |
| [`atari5200`](roms/atari5200/) | Atari 5200 | ✅ Oui | — | [115](roms/atari5200/) | 127 | 115 | [12](roms/atari5200/Jeux_manquants.txt) | 289 | 90,55 % | 39,79 % | — | — |
| [`atari7800`](roms/atari7800/) | Atari 7800 | ✅ Oui | — | [114](roms/atari7800/) | 116 | 114 | [2](roms/atari7800/Jeux_manquants.txt) | 341 | 98,28 % | 33,43 % | — | — |
| [`atarist`](roms/atarist/) | Atari ST | ✅ Oui | — | [1799](roms/atarist/) | 2116 | 1799 | [317](roms/atarist/Jeux_manquants.txt) | 9574 | 85,02 % | 18,79 % | — | — |
| [`atomiswave`](roms/atomiswave/) | Sammy Atomiswave | ✅ Oui | — | [28](roms/atomiswave/) | 28 | 28 | [0](roms/atomiswave/Jeux_manquants.txt) | 34 | 100,00 % | 82,35 % | — | — |
| [`bbcmicro`](roms/bbcmicro/) | Acorn BBC Micro | ✅ Oui | — | [2639](roms/bbcmicro/) | 4764 | 2639 | [2125](roms/bbcmicro/Jeux_manquants.txt) | 4433 | 55,39 % | 59,53 % | — | — |
| [`bennugd`](roms/bennugd/) | BennuGD | ✅ Oui | — | [2](roms/bennugd/) | 14 | 2 | [12](roms/bennugd/Jeux_manquants.txt) | 12 (partiel) | 14,29 % | N.C. | — | — |
| [`bk`](roms/bk/) | Elektronika BK | ⬜ Non traité | — | — | — | — | — | 35 | — | 0,00 % | — | — |
| [`c64`](roms/c64/) | Commodore 64 | ✅ Oui | — | [2169](roms/c64/) | 2231 | 2169 | [62](roms/c64/Jeux_manquants.txt) | 3193 | 97,22 % | 67,93 % | — | — |
| [`cassettevision`](roms/cassettevision/) | Epoch Cassette Vision | ⬜ Non traité | — | — | — | — | — | 11 | — | 0,00 % | — | — |
| [`cdi`](roms/cdi/) | Philips CD-i | ✅ Oui | — | [134](roms/cdi/) | 142 | 134 | [8](roms/cdi/Jeux_manquants.txt) | 2283 | 94,37 % | 5,87 % | — | — |
| [`channelf`](roms/channelf/) | Fairchild Channel F | ✅ Oui | — | [34](roms/channelf/) | 34 | 34 | [0](roms/channelf/Jeux_manquants.txt) | 32 | 100,00 % | N.C. | — | — |
| [`colecovision`](roms/colecovision/) | ColecoVision | ✅ Oui | — | [169](roms/colecovision/) | 189 | 169 | [20](roms/colecovision/Jeux_manquants.txt) | 178 | 89,42 % | 94,94 % | — | — |
| [`creativision`](roms/creativision/) | VTech CreatiVision | ✅ Oui | — | [16](roms/creativision/) | 17 | 16 | [1](roms/creativision/Jeux_manquants.txt) | 31 | 94,12 % | 51,61 % | — | — |
| [`daphne`](roms/daphne/) | Arcade LaserDisc (Daphne) | ✅ Oui | — | [19](roms/daphne/) | 19 | 19 | [0](roms/daphne/Jeux_manquants.txt) | 72 (partiel) | 100,00 % | N.C. | — | — |
| [`dice`](roms/dice/) | Arcade à logique discrète (DICE) | ✅ Oui | — | [10](roms/dice/) | 10 | 10 | [0](roms/dice/Jeux_manquants.txt) | 21 | 100,00 % | 47,62 % | — | — |
| [`dos`](roms/dos/) | PC MS-DOS | ⬜ Non traité | — | — | — | — | — | 15229 | — | 0,00 % | — | — |
| [`dragon`](roms/dragon/) | Dragon 32 / 64 | ✅ Oui | — | [293](roms/dragon/) | 536 | 293 | [243](roms/dragon/Jeux_manquants.txt) | 607 | 54,66 % | 48,27 % | — | — |
| [`dreamcast`](roms/dreamcast/) | Sega Dreamcast | ✅ Oui | — | [361](roms/dreamcast/) | 361 | 361 | [0](roms/dreamcast/Jeux_manquants.txt) | 1469 | 100,00 % | 24,57 % | — | — |
| [`easyrpg`](roms/easyrpg/) | EasyRPG | ⬜ Non traité | — | — | — | — | — | 64 (partiel) | — | N.C. | — | — |
| [`enterprise`](roms/enterprise/) | Enterprise 64 / 128 | ✅ Oui | — | [708](roms/enterprise/) | 1146 | 708 | [438](roms/enterprise/Jeux_manquants.txt) | 1934 | 61,78 % | 36,61 % | — | — |
| [`exl100`](roms/exl100/) | Exelvision EXL 100 | ✅ Oui | — | [42](roms/exl100/) | 83 | 42 | [41](roms/exl100/Jeux_manquants.txt) | 100 | 50,60 % | 42,00 % | — | — |
| [`fbneo`](roms/fbneo/) | FinalBurn Neo (arcade) | ✅ Oui | — | [15476](roms/fbneo/) | 16263 | 15476 | [787](roms/fbneo/Jeux_manquants.txt) | 7718 | 95,16 % | N.C. | — | — |
| [`fds`](roms/fds/) | Nintendo Famicom Disk System | ✅ Oui | — | [233](roms/fds/) | 238 | 233 | [5](roms/fds/Jeux_manquants.txt) | 435 | 97,90 % | 53,56 % | — | — |
| [`fm7`](roms/fm7/) | Fujitsu FM-7 | ✅ Oui | — | [363](roms/fm7/) | 630 | 363 | [267](roms/fm7/Jeux_manquants.txt) | 388 | 57,62 % | 93,56 % | — | — |
| [`fmtowns`](roms/fmtowns/) | Fujitsu FM Towns | ✅ Oui | — | [11](roms/fmtowns/) | 19 | 11 | [8](roms/fmtowns/Jeux_manquants.txt) | 921 | 57,89 % | 1,19 % | — | — |
| [`gamate`](roms/gamate/) | Bit Corporation Gamate | ✅ Oui | — | [58](roms/gamate/) | 60 | 58 | [2](roms/gamate/Jeux_manquants.txt) | 73 | 96,67 % | 79,45 % | — | — |
| [`game.com`](roms/game.com/) | Tiger Game.com | ⬜ Non traité | — | — | — | — | — | 23 | — | 0,00 % | — | — |
| [`gamecube`](roms/gamecube/) | Nintendo GameCube | ✅ Oui | — | [682](roms/gamecube/) | 682 | 682 | [0](roms/gamecube/Jeux_manquants.txt) | 3293 | 100,00 % | 20,71 % | — | — |
| [`gamegear`](roms/gamegear/) | Sega Game Gear | ✅ Oui | — | [277](roms/gamegear/) | 277 | 277 | [0](roms/gamegear/Jeux_manquants.txt) | 1128 | 100,00 % | 24,56 % | — | — |
| [`gb`](roms/gb/) | Nintendo Game Boy | ⬜ Non traité | — | — | — | — | — | 4612 | — | 0,00 % | — | — |
| [`gba`](roms/gba/) | Nintendo Game Boy Advance | ⬜ Non traité | — | — | — | — | — | 3701 | — | 0,00 % | — | — |
| [`gbc`](roms/gbc/) | Nintendo Game Boy Color | ⬜ Non traité | — | — | — | — | — | 3724 | — | 0,00 % | — | — |
| [`godot`](roms/godot/) | Godot Engine | ⬜ Non traité | — | — | — | — | — | 56 (partiel) | — | N.C. | — | — |
| [`gp32`](roms/gp32/) | GamePark GP32 | ⬜ Non traité | — | — | — | — | — | 28 | — | 0,00 % | — | — |
| [`gw`](roms/gw/) | Nintendo Game & Watch | ⬜ Non traité | — | — | — | — | — | 59 (partiel) | — | N.C. | — | — |
| [`gx4000`](roms/gx4000/) | Amstrad GX4000 | ⬜ Non traité | — | — | — | — | — | 58 | — | 0,00 % | — | — |
| [`hikaru`](roms/hikaru/) | Sega Hikaru | ⬜ Non traité | — | — | — | — | — | 8 (partiel) | — | N.C. | — | — |
| [`hng64`](roms/hng64/) | SNK Hyper Neo Geo 64 | ⬜ Non traité | — | — | — | — | — | 7 | — | 0,00 % | — | — |
| [`intellivision`](roms/intellivision/) | Mattel Intellivision | ⬜ Non traité | — | — | — | — | — | 466 | — | 0,00 % | — | — |
| [`jaguar`](roms/jaguar/) | Atari Jaguar | ⬜ Non traité | — | — | — | — | — | 323 | — | 0,00 % | — | — |
| [`jaguarcd`](roms/jaguarcd/) | Atari Jaguar CD | ⬜ Non traité | — | — | — | — | — | 31 | — | 0,00 % | — | — |
| [`lindbergh`](roms/lindbergh/) | Sega Lindbergh | ⬜ Non traité | — | — | — | — | — | 43 (partiel) | — | N.C. | — | — |
| [`loopy`](roms/loopy/) | Casio Loopy | ⬜ Non traité | — | — | — | — | — | 10 | — | 0,00 % | — | — |
| [`lowresnx`](roms/lowresnx/) | LowRes NX | ⬜ Non traité | — | — | — | — | — | 112 | — | 0,00 % | — | — |
| [`lutro`](roms/lutro/) | Lutro | ⬜ Non traité | — | — | — | — | — | 10 | — | 0,00 % | — | — |
| [`lynx`](roms/lynx/) | Atari Lynx | ⬜ Non traité | — | — | — | — | — | 552 | — | 0,00 % | — | — |
| [`macintosh`](roms/macintosh/) | Apple Macintosh | ⬜ Non traité | — | — | — | — | — | 57 | — | 0,00 % | — | — |
| [`mame`](roms/mame/) | MAME (arcade) | ⬜ Non traité | — | — | — | — | — | 17071 | — | 0,00 % | — | — |
| [`marty`](roms/marty/) | Fujitsu FM Towns Marty | ⬜ Non traité | — | — | — | — | — | 21 (partiel) | — | N.C. | — | — |
| [`mastersystem`](roms/mastersystem/) | Sega Master System | ⬜ Non traité | — | — | — | — | — | 1817 | — | 0,00 % | — | — |
| [`megadrive`](roms/megadrive/) | Sega Mega Drive | ⬜ Non traité | — | — | — | — | — | 7219 | — | 0,00 % | — | — |
| [`megaduck`](roms/megaduck/) | Mega Duck / Cougar Boy | ⬜ Non traité | — | — | — | — | — | 56 | — | 0,00 % | — | — |
| [`model1`](roms/model1/) | Sega Model 1 | ⬜ Non traité | — | — | — | — | — | 10 | — | 0,00 % | — | — |
| [`model2`](roms/model2/) | Sega Model 2 | ⬜ Non traité | — | — | — | — | — | 89 | — | 0,00 % | — | — |
| [`model3`](roms/model3/) | Sega Model 3 | ⬜ Non traité | — | — | — | — | — | 62 | — | 0,00 % | — | — |
| [`moonlight`](roms/moonlight/) | Moonlight Game Streaming | ⬜ Non traité | — | — | — | — | — | N/A | — | N/A | — | — |
| [`msx1`](roms/msx1/) | MSX | ⬜ Non traité | — | — | — | — | — | 596 | — | 0,00 % | — | — |
| [`msx2`](roms/msx2/) | MSX2 | ⬜ Non traité | — | — | — | — | — | 158 | — | 0,00 % | — | — |
| [`msxturbor`](roms/msxturbor/) | MSX turbo R | ⬜ Non traité | — | — | — | — | — | 77 | — | 0,00 % | — | — |
| [`mugen`](roms/mugen/) | M.U.G.E.N | ⬜ Non traité | — | — | — | — | — | 40 (partiel) | — | N.C. | — | — |
| [`multivision`](roms/multivision/) | Othello Multivision | ⬜ Non traité | — | — | — | — | — | 13 | — | 0,00 % | — | — |
| [`myvision`](roms/myvision/) | Nichibutsu My Vision | ⬜ Non traité | — | — | — | — | — | 2 | — | 0,00 % | — | — |
| [`n64`](roms/n64/) | Nintendo 64 | ⬜ Non traité | — | — | — | — | — | 1150 | — | 0,00 % | — | — |
| [`namcoes3`](roms/namcoes3/) | Namco System ES3 | ⬜ Non traité | — | — | — | — | — | 21 (partiel) | — | N.C. | — | — |
| [`namcos10`](roms/namcos10/) | Namco System 10 | ⬜ Non traité | — | — | — | — | — | 26 | — | 0,00 % | — | — |
| [`namcos11`](roms/namcos11/) | Namco System 11 | ⬜ Non traité | — | — | — | — | — | 35 | — | 0,00 % | — | — |
| [`namcos12`](roms/namcos12/) | Namco System 12 | ⬜ Non traité | — | — | — | — | — | 58 | — | 0,00 % | — | — |
| [`namcos22`](roms/namcos22/) | Namco System 22 | ⬜ Non traité | — | — | — | — | — | 41 | — | 0,00 % | — | — |
| [`namcos23`](roms/namcos23/) | Namco System 23 | ⬜ Non traité | — | — | — | — | — | 32 (partiel) | — | N.C. | — | — |
| [`naomi`](roms/naomi/) | Sega NAOMI | ⬜ Non traité | — | — | — | — | — | 262 | — | 0,00 % | — | — |
| [`naomi2`](roms/naomi2/) | Sega NAOMI 2 | ⬜ Non traité | — | — | — | — | — | 45 | — | 0,00 % | — | — |
| [`naomigd`](roms/naomigd/) | Sega NAOMI GD-ROM | ⬜ Non traité | — | — | — | — | — | 87 | — | 0,00 % | — | — |
| [`nds`](roms/nds/) | Nintendo DS | ⬜ Non traité | — | — | — | — | — | 13372 | — | 0,00 % | — | — |
| [`neogeo`](roms/neogeo/) | SNK Neo Geo AES / MVS | ⬜ Non traité | — | — | — | — | — | 278 | — | 0,00 % | — | — |
| [`neogeocd`](roms/neogeocd/) | SNK Neo Geo CD | ⬜ Non traité | — | — | — | — | — | 112 | — | 0,00 % | — | — |
| [`nesica`](roms/nesica/) | Taito NESiCAxLive | ⬜ Non traité | — | — | — | — | — | 51 (partiel) | — | N.C. | — | — |
| [`nes`](roms/nes/) | Nintendo Entertainment System | ⬜ Non traité | — | — | — | — | — | 16727 | — | 0,00 % | — | — |
| [`n-gage`](roms/n-gage/) | Nokia N-Gage | ⬜ Non traité | — | — | — | — | — | 5 | — | 0,00 % | — | — |
| [`ngp`](roms/ngp/) | SNK Neo Geo Pocket | ⬜ Non traité | — | — | — | — | — | 9 | — | 0,00 % | — | — |
| [`ngpc`](roms/ngpc/) | SNK Neo Geo Pocket Color | ⬜ Non traité | — | — | — | — | — | 106 | — | 0,00 % | — | — |
| [`o2em`](roms/o2em/) | Magnavox Odyssey² / Philips Videopac | ⬜ Non traité | — | — | — | — | — | 125 | — | 0,00 % | — | — |
| [`openbor`](roms/openbor/) | OpenBOR | ⬜ Non traité | — | — | — | — | — | 23 (partiel) | — | N.C. | — | — |
| [`oricatmos`](roms/oricatmos/) | Oric-1 / Oric Atmos | ⬜ Non traité | — | — | — | — | — | 630 | — | 0,00 % | — | — |
| [`p2000t`](roms/p2000t/) | Philips P2000T | ⬜ Non traité | — | — | — | — | — | 40 | — | 0,00 % | — | — |
| [`palm`](roms/palm/) | Palm OS | ⬜ Non traité | — | — | — | — | — | 544 | — | 0,00 % | — | — |
| [`pc6001`](roms/pc6001/) | NEC PC-6001 | ⬜ Non traité | — | — | — | — | — | 108 | — | 0,00 % | — | — |
| [`pc66`](roms/pc66/) | NEC PC-6600 | ⬜ Non traité | — | — | — | — | — | 147 (partiel) | — | N.C. | — | — |
| [`pc88`](roms/pc88/) | NEC PC-8800 | ⬜ Non traité | — | — | — | — | — | 2774 | — | 0,00 % | — | — |
| [`pc98`](roms/pc98/) | NEC PC-9800 | ⬜ Non traité | — | — | — | — | — | 4085 | — | 0,00 % | — | — |
| [`pcengine`](roms/pcengine/) | NEC PC Engine / TurboGrafx-16 | ⬜ Non traité | — | — | — | — | — | 488 | — | 0,00 % | — | — |
| [`pcenginecd`](roms/pcenginecd/) | NEC PC Engine CD-ROM² | ⬜ Non traité | — | — | — | — | — | 494 | — | 0,00 % | — | — |
| [`pcfx`](roms/pcfx/) | NEC PC-FX | ⬜ Non traité | — | — | — | — | — | 79 | — | 0,00 % | — | — |
| [`pcv2`](roms/pcv2/) | Benesse Pocket Challenge v2 | ⬜ Non traité | — | — | — | — | — | 75 | — | 0,00 % | — | — |
| [`pico`](roms/pico/) | Sega Pico | ⬜ Non traité | — | — | — | — | — | 356 | — | 0,00 % | — | — |
| [`pico8`](roms/pico8/) | PICO-8 | ⬜ Non traité | — | — | — | — | — | 882 | — | 0,00 % | — | — |
| [`pokemini`](roms/pokemini/) | Nintendo Pokémon Mini | ⬜ Non traité | — | — | — | — | — | 42 | — | 0,00 % | — | — |
| [`ports`](roms/ports/) | Ports de jeux | ⬜ Non traité | — | — | — | — | — | 68 (partiel) | — | N.C. | — | — |
| [`ps2`](roms/ps2/) | Sony PlayStation 2 | ⬜ Non traité | — | — | — | — | — | 11110 | — | 0,00 % | — | — |
| [`psp`](roms/psp/) | Sony PlayStation Portable | ⬜ Non traité | — | — | — | — | — | 6054 | — | 0,00 % | — | — |
| [`psx`](roms/psx/) | Sony PlayStation | ✅ Oui | — | [17](roms/psx/) | 276 | 17 | [259](roms/psx/Jeux_manquants.txt) | 10102 | 6,16 % | 0,17 % | — | — |
| [`pv1000`](roms/pv1000/) | Casio PV-1000 | ⬜ Non traité | — | — | — | — | — | 13 | — | 0,00 % | — | — |
| [`pyuuta`](roms/pyuuta/) | Tomy Pyūta | ⬜ Non traité | — | — | — | — | — | 12 | — | 0,00 % | — | — |
| [`samcoupe`](roms/samcoupe/) | MGT SAM Coupé | ⬜ Non traité | — | — | — | — | — | 203 | — | 0,00 % | — | — |
| [`satellaview`](roms/satellaview/) | Nintendo Satellaview | ⬜ Non traité | — | — | — | — | — | 518 | — | 0,00 % | — | — |
| [`saturn`](roms/saturn/) | Sega Saturn | ⬜ Non traité | — | — | — | — | — | 2060 | — | 0,00 % | — | — |
| [`scummvm`](roms/scummvm/) | ScummVM | ⬜ Non traité | — | — | — | — | — | 11710 | — | 0,00 % | — | — |
| [`scv`](roms/scv/) | Epoch Super Cassette Vision | ✅ Oui | — | [35](roms/scv/) | 35 | 35 | [0](roms/scv/Jeux_manquants.txt) | 32 | 100,00 % | N.C. | — | — |
| [`sega32x`](roms/sega32x/) | Sega 32X | ⬜ Non traité | — | — | — | — | — | 133 | — | 0,00 % | — | — |
| [`segacd`](roms/segacd/) | Sega Mega-CD / Sega CD | ⬜ Non traité | — | — | — | — | — | 440 | — | 0,00 % | — | — |
| [`segaring`](roms/segaring/) | Sega RingEdge / RingWide | ⬜ Non traité | — | — | — | — | — | 45 (partiel) | — | N.C. | — | — |
| [`sg1000`](roms/sg1000/) | Sega SG-1000 | ⬜ Non traité | — | — | — | — | — | 366 | — | 0,00 % | — | — |
| [`sharpmz`](roms/sharpmz/) | Sharp MZ | ⬜ Non traité | — | — | — | — | — | 173 | — | 0,00 % | — | — |
| [`snes`](roms/snes/) | Super Nintendo (SNES) | ⬜ Non traité | — | — | — | — | — | 6306 | — | 0,00 % | — | — |
| [`solarus`](roms/solarus/) | Solarus | ⬜ Non traité | — | — | — | — | — | 6 (partiel) | — | N.C. | — | — |
| [`sordm5`](roms/sordm5/) | Sord M5 | ⬜ Non traité | — | — | — | — | — | 96 | — | 0,00 % | — | — |
| [`spectravideo`](roms/spectravideo/) | Spectravideo SVI | ⬜ Non traité | — | — | — | — | — | 218 | — | 0,00 % | — | — |
| [`stv`](roms/stv/) | Sega ST-V | ⬜ Non traité | — | — | — | — | — | 101 | — | 0,00 % | — | — |
| [`sufami`](roms/sufami/) | Bandai Sufami Turbo | ⬜ Non traité | — | — | — | — | — | 13 | — | 0,00 % | — | — |
| [`superacan`](roms/superacan/) | Funtech Super A'Can | ⬜ Non traité | — | — | — | — | — | 12 | — | 0,00 % | — | — |
| [`supergrafx`](roms/supergrafx/) | NEC SuperGrafx | ⬜ Non traité | — | — | — | — | — | 5 | — | 0,00 % | — | — |
| [`supervision`](roms/supervision/) | Watara Supervision | ⬜ Non traité | — | — | — | — | — | 72 | — | 0,00 % | — | — |
| [`taitotypex`](roms/taitotypex/) | Taito Type X | ⬜ Non traité | — | — | — | — | — | 54 (partiel) | — | N.C. | — | — |
| [`thomson`](roms/thomson/) | Thomson MO / TO | ⬜ Non traité | — | — | — | — | — | 597 | — | 0,00 % | — | — |
| [`ti994a`](roms/ti994a/) | Texas Instruments TI-99/4A | ⬜ Non traité | — | — | — | — | — | 53 | — | 0,00 % | — | — |
| [`tic80`](roms/tic80/) | TIC-80 | ⬜ Non traité | — | — | — | — | — | 3410 | — | 0,00 % | — | — |
| [`trs80coco`](roms/trs80coco/) | Tandy TRS-80 Color Computer | ⬜ Non traité | — | — | — | — | — | 302 | — | 0,00 % | — | — |
| [`uzebox`](roms/uzebox/) | Uzebox | ⬜ Non traité | — | — | — | — | — | 65 | — | 0,00 % | — | — |
| [`vc4000`](roms/vc4000/) | Interton VC 4000 | ⬜ Non traité | — | — | — | — | — | 56 | — | 0,00 % | — | — |
| [`vectrex`](roms/vectrex/) | GCE Vectrex | ⬜ Non traité | — | — | — | — | — | 42 | — | 0,00 % | — | — |
| [`vg5000`](roms/vg5000/) | Philips VG5000 | ⬜ Non traité | — | — | — | — | — | 84 | — | 0,00 % | — | — |
| [`vic20`](roms/vic20/) | Commodore VIC-20 | ⬜ Non traité | — | — | — | — | — | 193 | — | 0,00 % | — | — |
| [`videopacplus`](roms/videopacplus/) | Philips Videopac+ | ⬜ Non traité | — | — | — | — | — | 31 | — | 0,00 % | — | — |
| [`vircon32`](roms/vircon32/) | Vircon32 | ⬜ Non traité | — | — | — | — | — | 55 | — | 0,00 % | — | — |
| [`virtualboy`](roms/virtualboy/) | Nintendo Virtual Boy | ⬜ Non traité | — | — | — | — | — | 64 | — | 0,00 % | — | — |
| [`vpinball`](roms/vpinball/) | Visual Pinball | ⬜ Non traité | — | — | — | — | — | 2696 (partiel) | — | N.C. | — | — |
| [`vsmile`](roms/vsmile/) | VTech V.Smile | ⬜ Non traité | — | — | — | — | — | 410 | — | 0,00 % | — | — |
| [`wasm4`](roms/wasm4/) | WASM-4 | ⬜ Non traité | — | — | — | — | — | 151 | — | 0,00 % | — | — |
| [`wii`](roms/wii/) | Nintendo Wii | ⬜ Non traité | — | — | — | — | — | 6559 | — | 0,00 % | — | — |
| [`win9x`](roms/win9x/) | Microsoft Windows 9x | ⬜ Non traité | — | — | — | — | — | 41 (partiel) | — | N.C. | — | — |
| [`wswan`](roms/wswan/) | Bandai WonderSwan | ⬜ Non traité | — | — | — | — | — | 218 | — | 0,00 % | — | — |
| [`wswanc`](roms/wswanc/) | Bandai WonderSwan Color | ⬜ Non traité | — | — | — | — | — | 227 | — | 0,00 % | — | — |
| [`xbox`](roms/xbox/) | Microsoft Xbox | ⬜ Non traité | — | — | — | — | — | 2562 | — | 0,00 % | — | — |
| [`x1`](roms/x1/) | Sharp X1 | ⬜ Non traité | — | — | — | — | — | 218 | — | 0,00 % | — | — |
| [`x68000`](roms/x68000/) | Sharp X68000 | ⬜ Non traité | — | — | — | — | — | 2314 | — | 0,00 % | — | — |
| [`zmachine`](roms/zmachine/) | Z-machine (Infocom) | ⬜ Non traité | — | — | — | — | — | 140 | — | 0,00 % | — | — |
| [`zx81`](roms/zx81/) | Sinclair ZX81 | ⬜ Non traité | — | — | — | — | — | 1216 | — | 0,00 % | — | — |
| [`zxspectrum`](roms/zxspectrum/) | Sinclair ZX Spectrum | ⬜ Non traité | — | — | — | — | — | 49413 | — | 0,00 % | — | — |
| **TOTAL** | **165 systèmes** | **42 / 165** | **120** | **31851** | **36251** | **31438** | **4813** | — | **86,72 %** | — | — | — |
