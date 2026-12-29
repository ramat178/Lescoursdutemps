# Outil de fabrication des vidéos d'histoire-géo

Fabrique des vidéos verticales (1080 x 1920, 30 images/s) : voix, images, bruitages, musique et sous-titres. Toutes les images sont dessinées par le code. Aucune photo, aucun son externe.

## Lancer une vidéo sur GitHub
Onglet **Actions**, « Fabriquer une video », bouton **Run workflow**, numéro de la vidéo. Le fichier mp4 se récupère en bas de la page du lancement.

Autre façon : changer le numéro dans `a_fabriquer.txt`. Exemple : `3` fabrique la vidéo 3, `3 s5 s9` relit d'abord les phrases 5 et 9.

## Lancer une vidéo sur un ordinateur Windows
    pip install -r requirements.txt
    python preparer.py
    python scripts/episode.py 3 rendu                              (vidéos 2 à 7)
    python scripts/fabriquer_v1.py rendu tom --sans-mention        (vidéo 1)

Autres commandes : `episode.py 3 voix s5 s9` relit deux phrases, `episode.py 3 planche` donne un aperçu, `episode.py 2 son IMAGES.mp4 SORTIE.mp4` change seulement le son d'une vidéo de `extraits/`.

## Versions utilisées
Windows 11, Python 3.14.8, piper-tts 1.9.2, onnxruntime 1.32.0, numpy 2.5.5, ffmpeg 9.1, Chrome.

## Contenu
- `scripts/episode.py` : outil des vidéos 2 à 7. `DICO` contient les prononciations imposées, `TIMBRE` le réglage de la voix.
- `scripts/episodes/vN.py` : rythme, vitesses, bruitages. `vN.js` : images. `communs.js` : dessins partagés. `v0` : modèle à copier.
- `scripts/fabriquer_v1.py`, `script_video1.py`, `video1.js`, `voix_tom.py` : vidéo 1. `scene.html` et `fabriquer.py` servent à toutes.
- `scripts/musique.py` : musique et effets, calculés. Chaque `scripts/episodes/vN.py` contient sa musique (`MUSIQUE`) et ses effets (`SONS2`), `v1.py` compris. La vidéo 5 reste sobre : ni tambour, ni cuivre.
- `textes_recus/` : textes lus, sous-titres et sources.
- `voix_tom/` : phrases déjà enregistrées.

## Garder la même direction artistique
- **Toujours Windows** (`windows-latest`). Avec une autre police, les vidéos ne se ressembleraient plus : `preparer.py` s'arrête s'il en manque une.
- **Garder les phrases de `voix_tom/`.** La voix varie un peu à chaque lecture : ne relire que les phrases à corriger.
- Nombres en lettres dans le texte lu, sous-titres à la hauteur 1340, aucun bruitage sur le début d'un mot.

## Droits
- **Polices Bahnschrift, Impact, Georgia, Segoe (Microsoft)** : interdit de les copier ici. L'outil utilise celles installées avec Windows.
- **Voix Piper `fr_FR-tom-medium`** : [fiche du modèle](https://huggingface.co/rhasspy/piper-voices/blob/main/fr/fr_FR/tom/medium/MODEL_CARD), licence AGPLv3 indiquée. Le modèle est téléchargé, pas copié ici. Ne jamais présenter cette voix comme celle d'une vraie personne.
- **Images, musique et bruitages** : créés par ce code.

## Publier avec Buffer
- `scripts/buffer_test.py` (« Tester la liaison Buffer ») : lit les pages reliées, ne publie rien.
- `lots/NOM.json` : les vidéos d'un lot, avec l'heure de Paris et le texte de chaque réseau. Modèle : `lots/essai.json`.
- « Programmer un lot dans Buffer » : essai à blanc par défaut. Pour un vrai envoi, il faut `"valide": true` dans le lot **et** `PROGRAMMER` au lancement. Le propriétaire de la chaîne valide chaque lot avant.
- Signalement IA : envoyé à TikTok et Instagram, pas à YouTube (animation non réaliste, [dispensée](https://support.google.com/youtube/answer/14328491)).
