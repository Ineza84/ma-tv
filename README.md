# Bouquet TV — V0.5.0

Version principale dérivée de la V0.4.0 validée sur Philips Titan OS en mode ?remote=1. Hébergement statique GitHub Pages ; aucun serveur personnel requis.

## Déploiement
Base : archive main du commit c5482e791beab8cc84277ba146424753f1e2e56a. Remplacer index.html, channels.json et README.md ; ajouter flags/fr.svg, scripts/check_streams.py, approved-streams.json, stream-history.jsonl et .github/workflows/stream-maintenance.yml. Les fichiers de diagnostic et la sauvegarde V0.3.4 sont conservés. Ne publier que les flux dont les droits de diffusion et d’utilisation ont été vérifiés.

## Navigation
- Clic/OK sur une chaîne : lecture plein écran. P+ (PageUp/33) et P− (PageDown/34) : zapping en boucle en plein écran ; ChannelUp/Down également reconnus. Volume laissé au système.
- Retour (Backspace/8) : ferme les réglages ou quitte le plein écran ; dans le catalogue, revient dans l’historique si disponible, sinon comportement natif du navigateur. Escape ne déclenche pas de navigation historique.
- Curseur visible dans le catalogue. Le masquage CSS en plein écran n’a pas fonctionné sur le Philips testé.
- Mode directionnel activé par défaut ; ?remote=1 reste compatible. Convertit les petits déplacements en focus et OK en activation. Limites aux bords de l’écran ; ajouter ?remote=0 pour retrouver le curseur classique (notamment sur ordinateur).
- Qualité mémorisée par chaîne ; TF1 720p par défaut, autres en automatique. 6ter maximum constaté 720p. HLS.js inchangé.

## Validation
Sur V0.4.0 avec ?remote=1, l’utilisateur a confirmé le plein écran, le zapping en boucle, les fonctions Retour, les réglages et la navigation directionnelle sur son Philips. Le curseur natif reste visible. V0.4.1 active ce même mode par défaut ; vérifier après déploiement.

## Sources
Les huit URL existantes sont conservées. Les quatre nouvelles références (France 4, TFX, TF1 Séries Films, Africanews French) proviennent du catalogue Famelack ; leurs droits et leur lecture locale restent à vérifier. La disponibilité technique ne vaut pas autorisation de lecture ou de publication ; vérifier les droits et n’utiliser que des sources autorisées. Aucun contournement DRM ou géographique.

## Nouveautés V0.5.0
- Drapeau SVG français pour les chaînes francophones ; quatre chaînes supplémentaires, aucune chaîne portugaise ajoutée.
- Dimensions minimales et grille des boutons conservées ; la hauteur du lecteur hors plein écran s’adapte à l’espace disponible.
- Navigation existante conservée. Tests réels sur Philips à effectuer.

## Maintenance automatique
- Dans Settings → Pages → Build and deployment → Source, choisir GitHub Actions (une seule fois). Le workflow publie sur chaque push main et après maintenance réussie. Autoriser les écritures du workflow sur le dépôt si la politique du compte le nécessite. Ne pas remplacer un autre workflow Pages existant sans vérification.
- Contrôle quotidien à 05 h 00 Europe/Lisbon, ou manuel depuis Actions → Ma-TV - Maintenance et publication → Run workflow.
- Trois essais du flux principal, puis recherche Famelack/IPTV-org en cas d'échec. Pas de changement d'un flux fonctionnel. Les alternatives inconnues sont rapportées, pas publiées automatiquement.
- `approved-streams.json` : liste des URL de secours autorisées, par identifiant de chaîne. Exemple de structure (URL fictive) : `{"approved":{"france2":["https://example.org/authorized.m3u8"]}}`. N'y inscrire que des URL dont les droits, la chaîne, la langue, la qualité et la lecture locale ont été confirmés. La liste est initialement vide : aucun secours n'a été validé indépendamment. Une fois approuvé, un secours est testé deux fois et promu automatiquement si le principal échoue. Historique dans `stream-history.jsonl` et Git. Aucune chaîne supprimée.
- Le lecteur tente les URL de secours approuvées après erreur de lecture. En l'absence de secours, conserver la chaîne et réessayer ultérieurement.
- Les vérifications GitHub ne garantissent pas la lecture depuis le Portugal ni la compatibilité Titan OS ; le contrôle n'est pas une preuve de droits. La planification peut être retardée ou désactivée après inactivité.
