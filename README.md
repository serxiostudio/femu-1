# FeMu-1

FeMu-1 emulates the M-VAVE FM-1 synthesizer on an Android phone. It runs the FM-1's firmware packages (`.fwsc`)
unmodified, and you can switch from one to another in a few taps.

**[Download the latest version](https://github.com/serxiostudio/femu-1/releases/latest)**

![The panel, with the stock firmware running](images/panel.png)

## What it does

- **Firmwares:** browse and search the community's firmwares, download them in the app, or open a `.fwsc` file of your own.
  Each one keeps its own patches and settings.
- **Panel:** all the knobs, buttons and keys, held sideways or upright. The FM-1's screen can fill the phone's.
- **MIDI in and out:** with USB devices and with other apps on the phone. MIDI learn assigns your controller to any control.
- **A real FM-1 as the panel:** with the [Tether](https://github.com/utopick/fm1-pocket) firmware on it, its knobs, buttons
  and keys work the app, and it shows the app's screen and lights. This is new, and tested so far only against an
  emulated unit.
- **Sound:** it goes on behind other apps and with the screen off. The buffer adapts by itself, or you can set it.

<img src="images/firmwares.png" width="320" alt="The list of firmwares to download">

## What you need

- Android 8.0 or later, on a 64-bit phone.
- A reasonably fast phone. The app emulates the FM-1's whole processor, so the heaviest firmwares can break up on a modest
  phone. The app shows how much of the CPU is in use.

## Install

1. On the phone, open the [latest release](https://github.com/serxiostudio/femu-1/releases/latest) and download the `.apk` file.
2. Open it. Android asks you to allow your browser to install apps.
3. Google Play Protect may warn about it, because the app does not come from Google Play.

New versions install over the old one and keep your patches. Uninstalling the app deletes them.

No firmware is included. Open **Firmwares** in the app, then **Download**, and pick one. The first time a firmware runs, the
app spends some seconds preparing its code.

## Licence and privacy

FeMu-1 is free of charge. It is not open source software; the open source parts in it keep their own licences.

- [Licence](LICENSE.txt)
- [Privacy](PRIVACY.txt): no accounts, analytics or ads. The app connects to the internet only to list and download firmwares.
- [Open source notices](OPEN-SOURCE-NOTICES.txt)
- [Thanks](THANKS.txt), above all to Joakim Eriksson for [fm1-emu](https://github.com/joakimeriksson/fm1-emu), the emulator inside

FeMu-1 is an independent project. It is not made, endorsed or supported by M-VAVE or by the authors of the firmwares.
