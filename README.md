# Ma TV — V0.3

Lecteur statique pour navigateur TV. GitHub héberge l'interface et le catalogue, pas les vidéos.

## Publication
1. Créer un dépôt public `ma-tv` sur GitHub.
2. Importer les trois fichiers à la racine du dépôt (pas le ZIP).
3. Settings > Pages > Deploy from a branch > main > /(root) > Save.
4. Ouvrir l'adresse fournie par GitHub Pages sur le Philips et l'ajouter aux favoris.
5. Tester la démonstration avec les flèches, OK, puis Plein écran. OK ou Retour pour sortir si la touche est transmise par le navigateur. Le mode de secours occupe le viewport si le plein écran natif est indisponible.

## Catalogue
Modifier `channels.json` depuis le PC. Le catalogue est rechargé à chaque ouverture ; un délai de propagation GitHub Pages reste possible. Une source activée doit disposer d'une URL HTTPS dont la publication et la lecture sont autorisées. Le dépôt est public : ne jamais y mettre des liens privés, des jetons ou des sources non autorisées. TF1 et M6 ont été testées sur PC mais leurs droits ne sont pas établis ; elles restent désactivées. France 2, France 3, France 5 et W9 restent non testées et désactivées. Seul le flux public de démonstration est actif. Le champ status est documentaire.

## Fonctionnement
Sélection au clavier directionnel et OK (Enter), qualité automatique par défaut, choix manuel dans Réglages, mémorisation locale de la dernière chaîne, trois tentatives de reconnexion sur erreur fatale temporaire. Pas de relance sur refus HTTP explicite 401/403/404/451. Un bouton Démarrer n'apparaît qu'en cas de blocage de lecture ou d'erreur récupérable. Pas de bouton Actualiser. La résolution est affichée hors du lecteur, jamais dans le plein écran. HLS.js est chargé depuis jsDelivr (version 1.7.4). Le site ne contourne pas CORS, DRM ou les restrictions territoriales. La réception des touches spécifiques et l'autoplay restent à vérifier sur Titan OS.

## Test local facultatif
`python -m http.server 8000`, puis http://localhost:8000/ ; le catalogue nécessite HTTP(S).
