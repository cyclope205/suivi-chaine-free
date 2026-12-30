# Suivi Chaîne Free

[![HACS: Custom](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/hacs/integration)
[![Release](https://img.shields.io/github/v/release/cyclope205/suivi-chaine-free)](https://github.com/cyclope205/suivi-chaine-free/releases)
[![Build](https://github.com/cyclope205/suivi-chaine-free/actions/workflows/validate.yml/badge.svg)](https://github.com/cyclope205/suivi-chaine-free/actions/workflows/validate.yml)
[![Tests](https://github.com/cyclope205/suivi-chaine-free/actions/workflows/tests.yml/badge.svg)](https://github.com/cyclope205/suivi-chaine-free/actions/workflows/tests.yml)
[![Issues](https://img.shields.io/github/issues/cyclope205/suivi-chaine-free)](https://github.com/cyclope205/suivi-chaine-free/issues)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/cyclope205/suivi-chaine-free/blob/main/LICENSE)
[![Downloads](https://img.shields.io/github/downloads/cyclope205/suivi-chaine-free/total)](https://github.com/cyclope205/suivi-chaine-free/releases)
[![Downloads latest](https://img.shields.io/github/downloads/cyclope205/suivi-chaine-free/latest/total)](https://github.com/cyclope205/suivi-chaine-free/releases/latest)
[![Stars](https://img.shields.io/github/stars/cyclope205/suivi-chaine-free)](https://github.com/cyclope205/suivi-chaine-free/stargazers)
[![Forks](https://img.shields.io/github/forks/cyclope205/suivi-chaine-free)](https://github.com/cyclope205/suivi-chaine-free/network/members)

---

### ❤️ Sponsors GitHub

<!--START_SECTION:github-sponsors-->
<!-- Aucun sponsor GitHub public actif pour le moment -->
<!--END_SECTION:github-sponsors-->

---
### ☕ Merci aux donateurs

<!--START_SECTION:paypal-->

<!--END_SECTION:paypal-->

<!--START_SECTION:buy-me-a-coffee-->
<!-- Les nouveaux dons seront ajoutés ici automatiquement -->
<!--END_SECTION:buy-me-a-coffee-->

---

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-cyclope205-ffdd00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://bmc-eight-red.vercel.app/api/donate?repo=suivi-chaine-free) [![PayPal](https://img.shields.io/badge/PayPal-Donate-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://bmc-eight-red.vercel.app/api/paypal?repo=suivi-chaine-free&amount=5)
<img src="https://raw.githubusercontent.com/cyclope205/suivi-chaine-free/main/custom_components/suivi_chaine_free/brand/icon.png" alt="Suivi Chaîne Free" width="32">

### ☕ Offrez-moi un café pour m'aider à rester éveillé et coder vos intégrations préférées !

En remerciement, votre nom apparaîtra (de façon anonymisée) dans la section « ☕ Merci aux donateurs » ci-dessus.

---

*[Français ci-dessous](#français)*

<img src="docs/images/carte-m6.png" alt="Carte Suivi Chaîne Free sur M6" width="460">

---

## English

Shows the channel currently playing on your Freebox Player in Home Assistant, with its logo, the programme title and artwork, in a TV-shaped card.

> [!WARNING]
> **Beta**: validated on the Freebox Player Révolution only. Devialet / Delta, Pop and Mini 4K are untested, testers welcome. Independent project, not affiliated with Free.

### Features

- `sensor.suivi_chaine_free`: current channel, refreshed every 3 seconds (`channel`, `app`, `logo`, `programme`, `jaquette` attributes).
- Built-in TV guide: [Programme TNT FR](https://github.com/cyclope205/programme-tnt-fr) is not required.
- `custom:suivi-chaine-free-card`, shipped with the integration, with screen width and logo size settings.
- One sensor per detected Player.

### Installation

1. HACS → ⋮ → **Custom repositories** → add `https://github.com/cyclope205/suivi-chaine-free`, category **Integration**.
2. Download **Suivi Chaîne Free**, then restart Home Assistant.
3. **Settings → Devices & services → Add integration → Suivi Chaine Free**, and confirm on the front of the Freebox Server.
4. In Freebox OS → Access management → Applications, enable **Freebox Player control** for the application.
5. Reload the integration, then add the card:

```yaml
type: custom:suivi-chaine-free-card
entity: sensor.suivi_chaine_free
```

Screenshots of each step are in the French section below.

### Support

Please use [GitHub issues](https://github.com/cyclope205/suivi-chaine-free/issues) only, with your Player model, Freebox Server, Home Assistant version and logs. Never post passwords or tokens.

### License

See [LICENSE](LICENSE).

---

## Français

> [!WARNING]
> Version **bêta** : validée sur Player Freebox Révolution. Bêta-testeurs recherchés sur Devialet / Delta, Pop et Mini 4K.
> Projet indépendant, non affilié à Free.

## 🧪 Support et retour — bêta-testeurs recherchés, Players non testés

Cette intégration n'a été testée et validée que sur le **Player Freebox Révolution**. Les Players suivants sont **non testés** à ce jour, et c'est là que j'ai besoin de toi :

| Player non testé | Ce qu'il faut vérifier |
| --- | --- |
| **Devialet / Delta** | Le capteur remonte-t-il la chaîne, le logo et le programme ? |
| **Pop** | Android TV : Free expose-t-il la chaîne en cours ? |
| **Mini 4K** | Android TV : Free expose-t-il la chaîne en cours ? |

Si tu possèdes un de ces Players, installe la bêta en suivant les étapes ci-dessous, puis **ouvre une issue sur ce dépôt** avec ton modèle exact de Player et de Freebox Server, ta version de Home Assistant, et le résultat : chaîne remontée ou non, logo, programme, jaquette, capture d'écran si possible. Même un « ça ne remonte rien sur Pop » est un retour utile.

> [!IMPORTANT]
> **Le support et les retours de test se font uniquement via les issues de ce dépôt** : pas de message privé, pas de commentaire Facebook. Comme ça, les réponses servent à tous les testeurs.
>
> 👉 **[Ouvrir une issue / demander du support](https://github.com/cyclope205/suivi-chaine-free/issues)**

---

## ✨ Fonctionnalités

| Domaine | Ce que ça fait |
| --- | --- |
| Capteur chaîne | `sensor.suivi_chaine_free` : nom de la chaîne en cours, mis à jour toutes les **3 secondes** |
| Logo | Logo de la chaîne, récupéré automatiquement |
| Programme | Titre du programme en cours, via un guide TV intégré |
| Jaquette | Image du programme en cours, affichée en plein écran dans la carte |
| Carte Lovelace | `custom:suivi-chaine-free-card`, livrée avec l'intégration, aucun fichier à ajouter |
| Réglages carte | Largeur de l'écran et taille du logo, curseurs + saisie précise dans l'éditeur visuel |
| Plusieurs Players | Découverte automatique, un capteur par Player détecté |
| Hors TV | État propre « Hors TV » quand le Player est en veille ou sur une autre application |

Programme TNT FR n'est **pas requis** : logo, programme et jaquette viennent du guide TV intégré. S'il est installé, ses données (dont les affiches TMDB) sont utilisées en priorité, sans conflit.

## 📺 Compatibilité

| Player | État |
| --- | --- |
| Freebox Révolution | ✅ Testé et validé |
| Devialet / Delta | 🧪 À valider (bêta-testeurs recherchés) |
| Pop | 🧪 À valider — Android TV, Free n'expose pas toujours la chaîne |
| Mini 4K | 🧪 À valider — Android TV, Free n'expose pas toujours la chaîne |

L'intégration lit la chaîne via l'API locale du Freebox Server. Elle ne modifie ni la Freebox ni le Player.

## ✅ Prérequis

- Home Assistant à jour.
- Freebox Server et Player sur le **même réseau local** que Home Assistant.
- Être **devant le Freebox Server** pendant l'appairage, pour valider sur l'écran ou la façade.
- Dans Freebox OS, « Permettre les nouvelles demandes d'associations » coché (Paramètres de la Freebox → Gestion des accès → Paramètres).

---

## 🚀 Installation, pas à pas

### Étape 1 — Installer les fichiers

**Via HACS (dépôt personnalisé)**

1. HACS → ⋮ → **Dépôts personnalisés**.
2. Ajoute `https://github.com/cyclope205/suivi-chaine-free`, catégorie **Intégration**.
3. Cherche **Suivi Chaîne Free**, clique sur **Télécharger**.
4. Redémarre Home Assistant.

**Ou en manuel**

1. Télécharge le ZIP de la [dernière release](https://github.com/cyclope205/suivi-chaine-free/releases).
2. Copie le dossier `custom_components/suivi_chaine_free` dans `config/custom_components/` de Home Assistant.
3. Redémarre Home Assistant.

Le résultat doit être exactement :

```text
config/
└── custom_components/
    └── suivi_chaine_free/
        ├── manifest.json
        ├── __init__.py
        ├── sensor.py
        └── …
```

### Étape 2 — Ajouter l'intégration dans Home Assistant

1. **Paramètres → Appareils et services → Ajouter une intégration**.
2. Cherche **Suivi Chaine Free** et clique dessus.
3. L'assistant lance l'appairage avec la Freebox : passe à l'étape 3 sans attendre, la demande expire au bout de quelques dizaines de secondes.

### Étape 3 — Valider l'appairage sur le Freebox Server

Va devant ton Freebox Server et autorise l'application :

- **Révolution** : flèche droite ▶ sur la façade, vers « Oui ».

  ![Appairage sur la façade du Freebox Server Révolution](docs/images/appairage-freebox.png)

- **Pop / Ultra** : bouton tactile ✓ clignotant sur l'afficheur.

  <img src="docs/images/appairage-pop.png" alt="Appairage sur Freebox Pop ou Ultra" width="420">

- **Delta / Devialet** : bouton de validation sur l'écran tactile.

Home Assistant affiche ensuite « Succès » et crée l'intégration, avec le capteur `sensor.suivi_chaine_free`. À ce stade, le capteur affiche encore « Hors TV » : il manque le droit Player, c'est l'étape 4.

### Étape 4 — Donner le droit « Contrôle du Freebox Player » dans Freebox OS

1. Ouvre **Freebox OS** : <http://mafreebox.freebox.fr>, et connecte-toi avec le mot de passe administrateur de la Freebox.

   ![Connexion à Freebox OS](docs/images/freebox-os.png)

2. Sur l'accueil, clique sur **Paramètres de la Freebox**.

   ![Accueil Freebox OS, Paramètres de la Freebox](docs/images/freebox-os-accueil.png)

3. En bas de la page, rubrique **Divers**, clique sur **Gestion des accès**.

   ![Paramètres de la Freebox, Gestion des accès en bas](docs/images/freebox-os-parametres.png)

4. Onglet **Applications** : clique sur le crayon ✏️ en face de « Suivi Chaine Free (Home Assistant) », coche **« Contrôle du Freebox Player »**, puis **OK**.

   ![Modification des droits d'accès, Contrôle du Freebox Player coché](docs/images/freebox-os-droits.png)

> Sans ce droit, le capteur reste sur « Hors TV ». C'est l'oubli le plus fréquent.

### Étape 5 — Recharger l'intégration et vérifier

1. Dans Home Assistant : **Paramètres → Appareils et services → Suivi Chaine Free → ⋮ → Recharger**.
2. Allume ton Player sur une chaîne, par exemple M6.
3. **Outils de développement → États** : `sensor.suivi_chaine_free` doit afficher le nom de la chaîne.
4. Change de chaîne avec la télécommande : le capteur suit en quelques secondes.

Aucun jeton à coller dans `configuration.yaml` : tout passe par l'interface.

### Étape 6 — Ajouter la carte TV à un tableau de bord

1. Ouvre ton tableau de bord, **Modifier** (crayon en haut à droite).
2. **Ajouter une carte → Manuel**, puis colle :

```yaml
type: custom:suivi-chaine-free-card
entity: sensor.suivi_chaine_free
```

3. Enregistre : l'écran TV affiche la jaquette du programme, le logo de la chaîne en haut à droite, et dessous le nom, le numéro et le programme en cours.

La carte suit la chaîne en cours, jaquette et logo compris :

<table>
  <tr>
    <td><img src="docs/images/carte-arte.png" alt="Carte Suivi Chaîne Free sur Arte"></td>
    <td><img src="docs/images/carte-w9.png" alt="Carte Suivi Chaîne Free sur W9"></td>
  </tr>
  <tr>
    <td><img src="docs/images/carte-tfx.png" alt="Carte Suivi Chaîne Free sur TFX"></td>
    <td><img src="docs/images/carte-m6.png" alt="Carte Suivi Chaîne Free sur M6"></td>
  </tr>
</table>

Sur téléphone, l'écran s'adapte à la largeur disponible sans déborder.

| Option | Défaut | Rôle |
| --- | --- | --- |
| `entity` | `sensor.suivi_chaine_free` | Capteur à afficher |
| `largeur_ecran` | `280` | Largeur de l'écran TV en pixels (180 à 520), réduite automatiquement sur petit écran |
| `taille_logo` | proportionnelle | Taille du logo de la chaîne en pixels (16 à 120) |

Ces réglages existent aussi dans l'éditeur visuel de la carte, en curseurs et en cases de saisie précise.

---

## 📡 Le capteur

| Attribut | Contenu |
| --- | --- |
| état | Nom de la chaîne en cours, ou « Hors TV » |
| `channel` | Numéro de la chaîne |
| `app` | Application en cours sur le Player |
| `logo` | URL du logo de la chaîne |
| `programme` | Titre du programme en cours |
| `jaquette` | URL de l'image du programme |

Exemple dans une carte markdown ou une automatisation :

```yaml
{{ states('sensor.suivi_chaine_free') }} · {{ state_attr('sensor.suivi_chaine_free', 'programme') }}
```

## 🔄 Mise à jour

- **HACS** : la mise à jour est proposée dans HACS, puis redémarre Home Assistant.
- **Manuelle** : remplace le dossier `suivi_chaine_free` par celui du nouveau ZIP, puis redémarre. L'appairage et la configuration sont conservés.

## 🗑️ Suppression

1. **Paramètres → Appareils et services → Suivi Chaine Free → ⋮ → Supprimer.**
2. HACS : désinstalle l'intégration, ou supprime le dossier `config/custom_components/suivi_chaine_free` en installation manuelle.
3. Redémarre Home Assistant.
4. Optionnel : révoque l'application dans Freebox OS → Paramètres de la Freebox → Gestion des accès → Applications.

## 🛠️ Dépannage

**L'intégration n'apparaît pas dans la liste (étape 2)**
Dossier au mauvais endroit (double `custom_components`), ou pas de redémarrage après la copie. Vérifie le chemin, redémarre, puis Ctrl+F5 dans le navigateur.

**L'appairage expire (étape 3)**
Tu n'étais pas devant le Server, ou les nouvelles associations sont désactivées dans Freebox OS. Coche l'option, puis relance l'ajout.

**Capteur toujours « Hors TV » (étape 5)**
Le droit « Contrôle du Freebox Player » n'est pas coché (étape 4), ou ton Player n'expose pas la chaîne (possible sur Pop / Mini 4K). Ouvre une issue avec ton modèle exact de Player.

**Logo ou jaquette manquant sur une chaîne**
Note le nom et le numéro exacts de la chaîne dans une issue : toutes les chaînes du bouquet n'ont pas forcément d'équivalent dans le guide TV.

**« Entité introuvable » sur la carte (étape 6)**
Le nom d'entité du YAML ne correspond pas au tien (plusieurs Players). Vérifie-le dans Outils de développement → États.

## 🐛 Support et retour — signaler un problème

Le support et les retours se font **uniquement via les issues GitHub de ce dépôt**, pas en message privé, pour que les réponses servent à tout le monde.

Dans ton issue, indique :

- Player exact (Révolution, Devialet/Delta, Pop, Mini 4K) et Freebox Server ;
- version de Home Assistant et de Suivi Chaîne Free ;
- l'étape où ça bloque, ce que tu attendais, ce que tu obtiens, capture d'écran si possible ;
- les lignes du journal parlant de `suivi_chaine_free` (Paramètres → Système → Journaux).

Ne colle jamais ton mot de passe Freebox, un jeton Home Assistant ou ton adresse IP publique dans une issue.

## 🙏 Crédits

- Guide TV : flux XMLTV de [XML-TV-Fr](https://github.com/racacax/XML-TV-Fr).
- Dans la lignée de [Programme TNT FR](https://github.com/cyclope205/programme-tnt-fr).

## 📄 Licence

Licence MIT, voir [LICENSE](LICENSE). Projet personnel, fourni tel quel, sans garantie. Freebox est une marque de Free ; ce projet n'est ni affilié ni approuvé par Free.
