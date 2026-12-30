# Los Santos Cleaning Service - The Ultimate GTA V Debloater

“- We’ll clean your house full of random and useless s\*\*t all for free!\*”

## Features:

- **Cross-Compatibility** - All written in Python. That means that it’s compatible with Windows, and Linux (and maybe any OS that can run GTA V and has Python. No guarantee if it works or not).
- **Automatic Version Recognition** - This script can detect if you’re running on Legacy, or Enhanced editions of GTA V. No need to randomly guess.
- **Restore Your Instance** - You can keep a local backup, or get a copy of the DLCPack from my Internet Archive page.
- **Dry-run Support** - This mode places all non-essential files and folders into a separate folder. If things go wrong, you can easily revert it without downloading an entire archive.
- **More Future Proofing** - Keeping the ‘patchday’ DLCs (basically updates the ) as they reduce the amount of bugs in the game. Although it can take a *bit* more storage, it’s honestly worth it.
- **Open Source** - Anyone can modify it, fork it, or do anything with it, all under the GNU GPLv3 license. I made this with love, I don’t want to get it crushed by someone else’s proprietary code.

## Why?

- People who don’t like to play Online, or only use singleplayer
- Save storage space as it contributes to most of GTA V’s install size
- Running on Linux since BattlEye blocks Online completely

## Requirements:

- GTA V (Legacy or Enhanced)
- Python (Python 3 or latest, recommended to run as $PATH with CMD/Terminal)
- Some terminal knowledge
- (If needed for restoring) Backup folder

## 

## Getting started

1. Download LSCS.py
2. If needed, visit my archive to download a copy of the DLCPack.
3. place LSCS.py inside your GTA V game folder (The script will check if it’s inside).
4. through CMD or Terminal, type `python/python3 LSCS.py` , or click on the script file

## Steps - Debloating

### Total Removal

1. Select `1` in the main menu and press enter.
2. Accept the warning, and it will start checking all of the required files.
3. Once files have been checked out, you will get an option to choose if you want to do a dry-run, or delete everything.
4. Type `REMOVE`, and the script will begin running.
5. When the script has finished, you can return to the main menu by tying `menu`, or press enter to leave the script.

### Dry-Run

1. Do the same thing in top, but type `safe` to put all files into the `DLC` folder.
2. Start GTA V and see if you can get into Story Mode
3. If you noticed any problems with the game, 

## Steps - Restoring

### Storing a backup guide

if you’re manually storing the DLCPack, structure your DLC folder like this:

```mermaid
The required DLCs will be shown along with the BE.exe
[The rest of the DLCS] repressents the non-essential DLCs
[patchday] is the title updates to the game
DLC/
├── BE.exe (GTA5_BE.exe for Legacy/GTA5_Enhanced.exe for Enhanced)
├── BattlEye/
├── mpairraces
├── mpbiker
├── mpchristmas2
├── mpheist
├── mplowrider
├── mpluxe
├── mpluxe2
├── mppatchesng
├── mpspecialraces
├── mpstunt
├── [patchday]
└── [The rest of the DLCS]
```

### Running the script

1. Prepare your backup folder by placing your GTAV_BE.exe/GTA5_Enhanced.exe,  and the BatllEye file with the rest of your dlcpacks, and rename the whole folder to ‘DLC’. (If your DLC folder is a zip, don’t worry! The script will also unzip it if it detects it and clean up on your request)
2. Start the script, and select `2` in the main menu.
3. Place your DLC folder in the your game’s directory, and press enter. (If the script fails to recognise you folder, it will cycle loop so you can try again)
4. After accepting, it will first drag BattlEye out of the folder, and the remaining files inside get place into the dlcpacks folder

## Disclaimers and future updates

The Los Santos Cleaning Service is not associated with Rockstar Games.

This script is intended to be used for debloating/restoring GTA V. You are on your own if you intend to use this outside the game, or lose critical files from running it. Always backup your game instance if you're concerned about data loss

I may have no plans to update this script When I post this as I don't want to spend all my time on fixing. If you have any issues and you want to fix it, you are welcome to fork my repository to modify or improve my script. Just remember to follow GPLv3 rules.

## Credits

[marsmiaMIA/GTA5-Debloat-tool-V2](https://github.com/marsmiaMIA/GTA5-Debloat-tool-V2) - Inspiring to code this project in Python

[TonicGaro/GTA5-Debloat](https://github.com/TonicGaro/GTA5-Debloat)- Creating the original project
