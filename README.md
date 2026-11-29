# GSQ — site statique (Pelican)

Site porté depuis Bolt 3 + thème « Solid State » (HTML5 UP, licence CCA 3.0)
vers [Pelican](https://getpelican.com/). Le dossier `template/` contient
l'ancien thème Bolt, gardé comme référence.

## Structure

```
content/
  pages/      sections du site (Bolt : contenttype « pages »)
  articles/   publications (Bolt : contenttype « entries »)
  images/     images des contenus
theme/
  templates/  gabarits Jinja2 (portés des .twig)
  static/     css, js, fonts, favicon (repris tels quels du thème)
pelicanconf.py
```

## Méta-données

- **Pages** : `Title`, `Slug`, `Date` (ordre des sections sur l'accueil),
  `Image` (chemin relatif à `content/images/` : fond d'en-tête + vignette),
  `Summary` (accroche), `Retour` (libellé du bouton de retour), `Gallery`.
- **Articles** : idem, plus `Parent` (= *slug* de la page de rattachement :
  apparaît dans la section correspondante de l'accueil et de sa page).
- `Status: hidden` : page non répertoriée (générée, accessible par URL,
  absente des listes).

Une galerie se rédige une image par ligne (indentée de 4 espaces), chemin
relatif à `content/images/`, légende optionnelle après `|` :

    Gallery:
        entries/2024/04/G0791190.jpg | Descente en rappel avec blocs de plongée
        entries/2024/04/G0801197.jpg | Préparation du matériel de plongée
        entries/2024/04/1714333836_G0761181.jpg

- Page d'accueil : `content/pages/accueil.md` (`Template: home`, cachée,
  occupe `/`). Listing paginé des publications : `/publications/`.

## Fonds d'écran

Configurables dans `pelicanconf.py`, chemins relatifs à `content/images/` :

| Réglage | Zone | Défaut |
|---|---|---|
| `BANNER_BACKGROUND` | bannière de l'accueil | image de substitution |
| `PAGE_HEADER_BACKGROUND` | en-tête des pages sans `Image` | image de substitution |
| `BODY_BACKGROUND` | fond général | image d'origine du thème |
| `FOOTER_BACKGROUND` | pied de page | image d'origine du thème |

La photo actuelle (`massar_bg.jpg`, la Perte de Massar) est dans
`content/images/` ; l'image de substitution est
`theme/static/images/bg-placeholder.svg`. L'en-tête d'une page reste
remplaçable individuellement via sa métadonnée `Image`.

## Utilisation

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

.venv/bin/pelican -lr                # dev : serveur + rechargement auto
.venv/bin/pelican content -o output -s publishconf.py   # build de prod
```

## Reste à faire

- [x] Export du contenu Bolt vers `content/` — voir `GSQ/export-bolt.py`
      (l'ancien site tournait sur **Bolt 4/5**, schéma EAV). 4 pages et
      35 entrées publiées, 225 images. Les contenus non publiés
      (« held ») sont importés en pages non répertoriées (`Status: hidden`) :
      accessibles par URL directe, absents des listes.
      Base relançable via `GSQ/relaunch-mariadb.sh` (podman, 127.0.0.1:33061).
- [x] Valeurs réelles : `SITENAME`, `PAYOFF`, menu (from `bolt/config`).
- [ ] Pied de page : années du copyright à mettre à jour.
- [ ] Vignettes générées à la construction (plugin `image_process`) à la
      place des images plein format dans les grilles.
- [ ] Redirections des anciennes URLs Bolt si nécessaire (les anciennes
      URLs `/entry/<slug>` et `/pages/<slug>` sont réécrites dans les
      contenus, mais pas de redirection HTTP côté serveur).

Notes :
- Pages non répertoriées : `quelques-photos`, `cavites-non-publiques`,
  `activite-sorties-hors-club-plongee-souterraine`. L'entrée publiée
  `grotte-de-folmont-barguelonne` rattache à la page non répertoriée
  `cavites-non-publiques` (bouton « Retour » présent, comme sur
  l'ancien site).
- Le champ `video` (embed) des entrées est vide pour tout le site :
  rien à migrer.
