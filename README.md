# YODO Wheels 4.7 · Windows 64 bits

Récupérez les logos Wheel de vos jeux depuis votre PC. Le logiciel conserve les originaux. La conversion en GIF DMD 128 × 32 est une opération séparée.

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

`d1df75c4c0a70549c354bac7ad6b5b6034c141e086d58bd2bf4f10088b9ad8fe`
