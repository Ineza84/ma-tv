# Bouquet TV — V0.4.0

Version principale candidate, à valider sur Philips Titan OS. Hébergement statique GitHub Pages ; aucun serveur personnel requis.

## Déploiement
Importer index.html, channels.json, README.md et backup-v034.html à la racine du dépôt. Conserver favicon.ico, tv-test.html et remote-test.html existants. La sauvegarde V0.3.4 locale utilise le catalogue courant (sans démonstration).

## Navigation
- Clic/OK sur une chaîne : lecture plein écran. P+ (PageUp/33) et P− (PageDown/34) : zapping en boucle en plein écran ; ChannelUp/Down également reconnus. Volume laissé au système.
- Retour (Backspace/8) : ferme les réglages ou quitte le plein écran ; dans le catalogue, revient dans l’historique si disponible, sinon comportement natif du navigateur. Escape ne déclenche pas de navigation historique.
- Curseur visible dans le catalogue. Le masquage CSS en plein écran n’a pas fonctionné sur le Philips testé.
- Mode directionnel expérimental : ajouter ?remote=1 à l’adresse. Convertit les petits déplacements en focus et OK en activation. Limites aux bords de l’écran ; revenir à l’adresse sans paramètre pour retrouver le curseur classique.
- Qualité mémorisée par chaîne ; TF1 720p par défaut, autres en automatique. 6ter maximum constaté 720p. HLS.js inchangé.

## Validation
Plein écran, Retour depuis plein écran et réglages accessibles constatés sur le téléviseur avec le lecteur expérimental. Zapping corrigé et Retour catalogue à retester sur la version principale. Ne pas considérer le mode directionnel comme validé.

## Sources
Les URL sont conservées à l’identique du catalogue local précédent, hormis la démonstration. La disponibilité technique ne vaut pas autorisation de lecture ou de publication ; vérifier les droits et n’utiliser que des sources autorisées. Aucun contournement DRM ou géographique.
