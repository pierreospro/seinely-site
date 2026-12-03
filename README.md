# seinely.com — site statique

Site vitrine du studio, en français (racine) et en anglais (`/en/`). HTML généré, CSS et JS sans dépendance, polices auto-hébergées, aucun cookie, aucun traceur.

## Structure

```
seinely-site/
├── build.py            # génère dist/ (aucune dépendance)
├── make_preview.py     # fabrique preview.html (fichier unique pour aperçu)
├── content_fr.py       # tout le contenu français
├── content_en.py       # tout le contenu anglais
├── INSPIRATION.md      # étude des sites de référence
├── src/
│   ├── style.css       # design system complet
│   ├── app.js          # menu, révélation au scroll, copie d'e-mail, formulaire mailto
│   ├── favicon.svg
│   └── fonts/          # woff2 Instrument Serif, Inter Tight, JetBrains Mono
└── dist/               # ← à téléverser tel quel
```

## Modifier le site

Le contenu est dans `content_fr.py` et `content_en.py`. Le gabarit (en-tête, navigation, pied de page, métadonnées) est dans `build.py`. Les styles sont dans `src/style.css`.

```bash
cd seinely-site
python3 build.py          # régénère dist/
python3 make_preview.py   # régénère preview.html
```

Aucun paquet à installer. Python 3.9+ suffit.

## Mise en ligne — GitHub Pages

En ligne sur **https://seinely.com** (dépôt `github.com/pierreospro/seinely-site`).

| Élément | Valeur |
|---|---|
| Branche `main` | le site publié — c'est ce que GitHub Pages sert |
| Branche `source` | ce générateur (`build.py`, `content_*.py`, `src/`) |
| DNS | géré chez IONOS, MX/SPF/DMARC/autodiscover inchangés |
| Apex | 4 × A → `185.199.108.153`, `.109.153`, `.110.153`, `.111.153` |
| `www` | CNAME → `pierreospro.github.io` (301 vers l'apex) |
| IPv6 | **aucun AAAA** — GitHub Pages ne sert pas IPv6 |

Mise à jour : `./deploy.sh` (régénère `dist/`, pousse sur `main`, Pages reconstruit en ~1 min).

Ne jamais éditer `main` à la main : la prochaine publication l'écrase. `dist/` est jetable — on modifie `content_*.py` / `src/` puis on reconstruit.

Ancienne piste IONOS (obsolète) : un hébergement mutualisé IONOS aurait aussi fonctionné, mais aucun espace web n'était rattaché au compte — le site est donc hébergé gratuitement sur GitHub Pages.

## À compléter avant publication

- [ ] **Boîte `contact@seinely.com`** : le domaine a bien des enregistrements MX IONOS, mais l'adresse doit exister réellement. Tous les liens du site pointent dessus.
- [ ] **Mentions légales** : dénomination, forme juridique, siège, SIREN/SIRET, RCS, TVA, directeur de publication, coordonnées de l'hébergeur. Les champs sont surlignés `à compléter` dans la page ; la page entière porte un bandeau « brouillon ».
- [ ] **Confidentialité** : identité du responsable de traitement et durée de conservation.
- [ ] **Statut des produits** : vérifier que « 01 en développement / 00 commercialisé » est toujours exact, et que FridgeMind est bien le nom public retenu.
- [ ] **Image de partage** (`og:image`, 1200×630) : non fournie. À produire et à déclarer dans `build.py`.
- [ ] **Hébergement** : le site est statique, il fonctionne sur un hébergement mutualisé IONOS sans base de données.

## Ce que le site affirme — et pourquoi

Le brief impose de ne rien inventer. Le site est donc écrit pour être vrai même dans ses manques :

- aucun témoignage, aucun logo client, aucun chiffre d'usage ;
- les produits sont publiés avec quatre états (en développement, bêta privée, en ligne, en exploration) ;
- le second produit n'a ni nom ni date, et la page le dit explicitement ;
- la forme juridique est annoncée « en cours de finalisation » au lieu d'être inventée ;
- le formulaire de contact n'envoie rien à un serveur : il ouvre la messagerie du visiteur ;
- les polices sont servies par le site, ce qui rend vraie la phrase « aucune ressource chargée depuis un domaine tiers ».

Conséquence directe pour AWS Activate : le site est fonctionnel, mais il ne prétend nulle part être une société immatriculée ni avoir des clients.

## Vérifications effectuées

- 12 pages générées ; les 16 URL internes (pages, CSS, JS, favicon, polices) répondent 200.
- Aucun débordement horizontal à 390 px, 780 px et 1440 px.
- Grille produits : 4 cellules de largeur identique (300 px à 1440 px), pastilles de statut sur une seule ligne.
- Contraste du texte courant : 9,7:1 ; texte secondaire : 4,9:1 (AA). Le gris initial (3,9:1) a été assombri.
- `sitemap.xml`, `robots.txt`, `hreflang` fr/en, JSON-LD `Organization` présents.

## Limites connues

- Pas de back-office : toute modification passe par `content_*.py` puis `build.py`.
- Pas de formulaire côté serveur (choix assumé : zéro collecte, zéro RGPD lourd).
- Pas d'`og:image` ; le partage social affichera titre et description sans visuel.
