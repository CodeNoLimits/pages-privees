# Pages privées (chiffrées)

Pages réservées à David, publiées sur GitHub Pages mais **chiffrées** (AES-GCM, clé dérivée du mot de passe) :
le dépôt est public, son contenu ne se lit qu'avec le mot de passe (`dn-secret PAGES_PRIVEES_PASSWORD`).

- `michael-grille/` : grille de prix du site de Michael (FR, et `/he/`). Pour David seul.

Ajouter une page : `uv run --with cryptography python chiffrer_pages.py <dossier_source> <dossier_de_sortie> PAGES_PRIVEES_PASSWORD`
(les liens absolus du site doivent déjà commencer par `/pages-privees/<dossier>/`). Images et CSS restent en clair.
