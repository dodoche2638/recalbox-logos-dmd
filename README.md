# YODO Wheels 4.7.6 · Windows 64 bits

Récupérez les logos Wheel de vos jeux depuis votre PC. Le logiciel conserve les originaux. La conversion en GIF DMD 128 × 32 est une opération séparée.

## Mise à jour

**[Correctif 4.7.6 pour une édition publique 4.7.x déjà installée](https://github.com/dodoche2638/recalbox-logos-dmd/raw/refs/heads/main/YODO_4.7.6_Correctif_GitHub.zip)** · Fermez YODO et sauvegardez `Collections`. Extrayez le correctif dans le dossier contenant `Lancer_V47.bat`, remplacez les deux fichiers du logiciel puis relancez-le. Vérifiez que le bandeau indique **4.7.6**.

## Nouveautés

- Reprenez la collecte sans répéter les recherches déjà conclues ou cochez **Retenter** pour les relancer.
- Retrouvez les images du dossier `Rapproches`, complétez les variantes et consultez le bilan CSV.
- Cochez les ROMs de plusieurs logos avant de valider la sélection en une fois.
- Cliquez sur une vignette pour agrandir le logo ou afficher son fichier dans l’Explorateur.

## Premier lancement

1. Extrayez tout le ZIP dans un nouveau dossier accessible en écriture.
2. Double-cliquez sur **Lancer_YODO.bat**. Gardez le dossier `parts` à côté. Le lanceur utilise Windows PowerShell pour assembler et vérifier les six parties hors ligne, puis extrait le logiciel dans `YODO_47`.
3. L’interface s’ouvre dans le navigateur local. Python est inclus. Pour les lancements suivants, utilisez le même bouton ou `YODO_47/Lancer_V47.bat`.

## Choisir les jeux

- **Mes gamelists réseau** lit les fichiers `gamelist.xml` de votre partage Recalbox, par exemple `\\RECALBOX\share\roms`. Aucune écriture sur la borne.
- **All games** démarre avec des listes vides. Dans **Catalogues DAT**, importez vos DAT ou utilisez les sources Libretro proposées pour 102 systèmes. La disponibilité de chaque source peut varier. Les catalogues détaillés privés et les taux de couverture des bases initiales sont exclus de cette édition.

La collecte consulte les fichiers locaux et le réseau Recalbox, puis ScreenScraper, LaunchBox et enfin les autres systèmes du PC. LaunchBox dépend des correspondances disponibles dans l’index. Validez les propositions entre systèmes avant de les appliquer.

ScreenScraper nécessite vos propres accès développeur et membre. Le logiciel utilise jusqu’à six threads selon votre compte. Ne partagez jamais vos identifiants. Les logos sont enregistrés dans `YODO_47/Collections`. Vérifiez les droits avant toute redistribution.

Pour une mise à jour, fermez les deux versions avant de copier votre ancien dossier `Collections` dans le nouveau dossier `YODO_47`. Gardez une sauvegarde et vérifiez les listes avant toute reprise.

[Guide détaillé](Guide_V47.txt) · [Dépôt des logos DMD](https://github.com/dodoche2638/recalbox-logos-dmd)

SHA-256 du ZIP interne reconstitué

`966dc1ccd852d81b97918cb93bdbf822273d49cce17402ca04dcae39fa28a66c`
