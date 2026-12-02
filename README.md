# Bouquet TV — V0.4.1

Version principale dérivée de la V0.4.0 validée sur Philips Titan OS en mode ?remote=1. Hébergement statique GitHub Pages ; aucun serveur personnel requis.

## Déploiement
Pour la mise à jour V0.4.1, remplacer uniquement index.html et README.md à la racine du dépôt. Conserver favicon.ico, tv-test.html et remote-test.html existants. La sauvegarde V0.3.4 locale utilise le catalogue courant (sans démonstration).

## Navigation
- Clic/OK sur une chaîne : lecture plein écran. P+ (PageUp/33) et P− (PageDown/34) : zapping en boucle en plein écran ; ChannelUp/Down également reconnus. Volume laissé au système.
- Retour (Backspace/8) : ferme les réglages ou quitte le plein écran ; dans le catalogue, revient dans l’historique si disponible, sinon comportement natif du navigateur. Escape ne déclenche pas de navigation historique.
- Curseur visible dans le catalogue. Le masquage CSS en plein écran n’a pas fonctionné sur le Philips testé.
- Mode directionnel activé par défaut ; ?remote=1 reste compatible. Convertit les petits déplacements en focus et OK en activation. Limites aux bords de l’écran ; ajouter ?remote=0 pour retrouver le curseur classique (notamment sur ordinateur).
- Qualité mémorisée par chaîne ; TF1 720p par défaut, autres en automatique. 6ter maximum constaté 720p. HLS.js inchangé.

## Validation
Sur V0.4.0 avec ?remote=1, l’utilisateur a confirmé le plein écran, le zapping en boucle, les fonctions Retour, les réglages et la navigation directionnelle sur son Philips. Le curseur natif reste visible. V0.4.1 active ce même mode par défaut ; vérifier après déploiement.

## Sources
Les URL sont conservées à l’identique du catalogue local précédent, hormis la démonstration. La disponibilité technique ne vaut pas autorisation de lecture ou de publication ; vérifier les droits et n’utiliser que des sources autorisées. Aucun contournement DRM ou géographique.
