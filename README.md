<p align="center">
  <img src="docs/assets/logo/uhs-logo-dark-256.png" alt="UHS logo" width="128">
</p>

# Ultimate Homebrewing Scale (UHS)

English | [Français](README.fr.md)

Ultimate Homebrewing Scale is a connected brewing scale you build yourself
around the M5Stack Dial. It reads your Brewfather recipes and guides every
weighing, from the grain bill to the hop additions, and fills your kegs by
weight.

<p align="center">
  <img src="docs/UserGuide/img/screen-launcher-en.webp" alt="The UHS launcher on the M5Stack Dial" width="240">
</p>

## What It Does

- **Scale**: a plain scale with tare, for anything outside a recipe.
- **Malt**: weighs the grain bill of a Brewfather batch, one malt at a time.
- **Hop**: weighs every hop addition and sorts them into numbered containers.
- **Keg**: fills a keg by weight and closes a 12 V solenoid valve when it is
  full (optional relay and valve).
- **Settings**: a setup portal on your smartphone for Wi-Fi, Brewfather,
  kegs, updates and configuration backup.

Instead of Brewfather, the scale can talk to any self-hosted brewing software
over a generic HTTP API (for example Brauwerk): it fetches batches and weighing
targets and reports weighings and keg fills. Setup and the event format are in
[HTTP_INTEGRATION.md](HTTP_INTEGRATION.md).

Everything is driven from the dial and its button; the application updates
itself over Wi-Fi, and an optional LiPo cell makes the scale portable. It speaks
English or French, in metric, US or Imperial units.

## Install and update

Flash the firmware from your browser (Chrome or Edge) at
[the web installer](https://captaincooklp.github.io/UltimateHomebrewingScale/). Once installed, the scale updates itself over Wi-Fi
from this repository's releases.

## Contributing

UHS runs on UIFlow2 / MicroPython on the ESP32-S3 of the M5Stack Dial.
[ARCHITECTURE.md](ARCHITECTURE.md) covers the hardware choices, the internals
(boot sequence, memory policy, updater, watchdog and lock recovery, standby,
backup format) and the development tools. Questions and bug reports go to the
[issue tracker](https://github.com/CaptainCookLP/UltimateHomebrewingScale/issues).

## License

This project is licensed under GPL-3.0. See [LICENSE](LICENSE).
