<p align="center">
  <img src="docs/assets/logo/uhs-logo-dark-256.png" alt="Logo UHS" width="128">
</p>

# Ultimate Homebrewing Scale (UHS)

[English](README.md) | Français

Ultimate Homebrewing Scale est une balance de brassage connectée à construire
soi-même autour du M5Stack Dial. Elle lit vos recettes Brewfather et guide
chaque pesée, des malts aux ajouts de houblon, et remplit vos fûts au poids.

<p align="center">
  <img src="docs/UserGuide/img/screen-launcher-fr.webp" alt="Le launcher UHS sur le M5Stack Dial" width="240">
</p>

## Ce qu'elle fait

- **Balance** : une balance simple avec tare, pour tout ce qui n'est pas dans
  une recette.
- **Malt** : pèse les malts d'un brassin Brewfather, un par un.
- **Houblon** : pèse chaque ajout de houblon et les répartit dans des
  contenants numérotés.
- **Fût** : remplit un fût au poids et ferme une électrovanne 12 V quand il
  est plein (relais et vanne en option).
- **Config** : un portail de configuration sur smartphone pour le Wi-Fi,
  Brewfather, les fûts, les mises à jour et la sauvegarde de la configuration.

À la place de Brewfather, la balance peut dialoguer avec n'importe quel
logiciel de brassage auto-hébergé via une API HTTP générique (par exemple
Brauwerk) : elle récupère les brassins et les quantités à peser, puis renvoie
les pesées et les remplissages de fûts. La configuration et le format des
événements sont décrits dans [HTTP_INTEGRATION.md](HTTP_INTEGRATION.md) (en anglais).

Tout se pilote avec la molette et son bouton ; l'application se met à jour par
le Wi-Fi, et une batterie LiPo optionnelle rend la balance portable. Elle parle
français ou anglais, en unités métriques, US ou impériales.

## Installer et mettre à jour

Flashez le firmware depuis votre navigateur (Chrome ou Edge) sur
[l'installateur web](https://captaincooklp.github.io/UltimateHomebrewingScale/). Ensuite, la balance se met à jour toute seule en
Wi-Fi depuis les releases de ce dépôt.

## Contribuer

UHS tourne sous UIFlow2 / MicroPython sur l'ESP32-S3 du M5Stack Dial.
[ARCHITECTURE.md](ARCHITECTURE.md) (en anglais) explique le choix du matériel,
décrit le fonctionnement interne (séquence de démarrage, politique mémoire,
mise à jour, watchdog et déblocage, veille, format de sauvegarde) et les
outils de développement. Les questions et les bugs se signalent dans les
[issues](https://github.com/CaptainCookLP/UltimateHomebrewingScale/issues).

## Licence

Ce projet est sous licence GPL-3.0. Voir [LICENSE](LICENSE).
