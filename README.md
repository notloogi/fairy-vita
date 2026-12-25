<div align="center">

# The Fairly OddParents: Breakin' Da Rules for PS Vita

<img src="docs/cover.png" alt="PS Vita cover of The Fairly OddParents: Breakin' Da Rules" width="300">

<br>

**An unofficial port that runs natively on the PS Vita.**

![Version 0.9.0 beta](https://img.shields.io/badge/version-0.9.0_beta-8e44ad?style=for-the-badge)
![Platform PS Vita](https://img.shields.io/badge/platform-PS_Vita-0070d1?style=for-the-badge)
![30 to 55 frames a second](https://img.shields.io/badge/speed-30--55_fps-2e9e4f?style=for-the-badge)

**[Download](../../releases)** &nbsp;•&nbsp;
[Requirements](#requirements) &nbsp;•&nbsp;
[Install](#install) &nbsp;•&nbsp;
[Status](#how-well-does-it-run) &nbsp;•&nbsp;
[Troubleshooting](#troubleshooting) &nbsp;•&nbsp;
[Credits](#credits)

</div>

---

> [!IMPORTANT]
> **You'll need to extract your own copy of the game.** The game's data files are not included, and please don't ask where to get them.

> [!NOTE]
> **This is a beta.** Every level loads and runs, but the game has not been played from start to finish on the Vita yet. Keep a spare save, and expect
> to find something.

## Requirements

- A PS Vita with HENkaku or Ensō, and VitaShell. *Enable Unsafe Homebrew* must be on in *Settings > HENkaku Settings*.
- `libshacccg.suprx`. Install it once with [ShaRKBR33D](https://github.com/Rinnegatamante/ShaRKBR33D).
- Your own copy of the game (North American Xbox version).
- About 1 GB free on `ux0:`.
- Optional: the [kubridge](https://github.com/bythos14/kubridge) plugin. With it, a crash leaves a report that helps to fix it.

## Install

### 1. The app

Install the `.vpk` with VitaShell.

### 2. The game files

Copy these from your own copy of the game to `ux0:data/fairy/`:

```
ux0:data/fairy/default.xbe
ux0:data/fairy/Fop.xbp
ux0:data/fairy/ResSfx.xbp
ux0:data/fairy/ResTex.xbp
ux0:data/fairy/Text.xbp
ux0:data/fairy/glyphs.xbp
ux0:data/fairy/music.xbp
ux0:data/fairy/Characters/
ux0:data/fairy/Cutscenes/
ux0:data/fairy/Levels/
ux0:data/fairy/Sound/
ux0:data/fairy/Speech/
```

### 3. The videos (optional)

The Vita cannot play the originals, so they have to be converted to `ux0:data/fairy/Video/<name>.mp4`. The helper below does it.
Without them the game works and skips its logos, trailers and bonus videos.

### The helper

**It does steps 2 and 3 on a PC.** It needs [Python 3](https://www.python.org/downloads/), and [ffmpeg](https://ffmpeg.org/) for the videos
(on the PATH, or next to the script). On Windows, drag your own copy onto `prepare_files.bat`. Elsewhere:

```sh
python3 prepare_files.py "path/to/your/copy"
```

It makes a folder named `fairy`. Copy that whole folder to `ux0:data/`.

### Good to know

- The first start or two after installing can be slow for a minute. That passes.
- The game shows Xbox button names on the screen.
- In the first room Timmy only starts to walk after the game has asked for R, R again, and L.

## How well does it run?

Tested on a PS Vita 1000 with firmware 3.60, at the normal top speed of 444 MHz.

| Area | Result |
|---|---|
| **Speed** | About 30 to 55 frames a second in test runs of every level. The busiest views are drawn a little less sharp to keep the speed. |
| **Working** | All levels start, saving and loading, sound, speech, cutscenes, all videos, sleep and wake. |
| **Not tested yet** | Every level to its end, the ending and credits, sessions of several hours, the Vita 2000, and PS TV (which has no rear touch for White and Black). |

## Troubleshooting

| What you see | What to do |
|---|---|
| **"Game files missing"** | The message names the first missing file. Check that `default.xbe` is right in `ux0:data/fairy/`, not in a folder below it. |
| **"This version of the game is not supported"** | Only the North American Xbox version works. |
| **"Shader compiler missing"** | Install `libshacccg.suprx` with ShaRKBR33D. |
| **A crash or freeze** | Look in `ux0:data/fairy/crashes/` and send the newest `.txt` files with your report in an [issue](../../issues), with what you were doing. They hold technical details of the game and the last buttons pressed. |

Saves are in `ux0:data/fairy/UDATA/`. Updating the `.vpk` keeps them.

## Credits

- [xboxrecomp](https://github.com/sp00nznet/xboxrecomp) by sp00nz and contributors
- [DestroyAllHumans2-Vita](https://github.com/arielxflores/DestroyAllHumans2-Vita) by arielxflores: the Vita runtime this port builds on
- [vitaGL](https://github.com/Rinnegatamante/vitaGL), [vitaShaRK](https://github.com/Rinnegatamante/vitaShaRK) and
  [math-neon](https://github.com/Rinnegatamante/math-neon), by or maintained by Rinnegatamante
- [SceShaccCgExt](https://github.com/bythos14/SceShaccCgExt) and [kubridge](https://github.com/bythos14/kubridge) by bythos14
- [VitaSDK](https://vitasdk.org/)

Licences and versions of these are in [`licenses/`](licenses/).

vitaGL, vitaShaRK and pthread-embedded are under the LGPL. Their source, and what it takes to relink the port with a changed version of them, is in
`fairy-vita-0.9.0-relink-kit.zip` on the [release page](../../releases). You don't need it to play.

## Legal

This is a fan project. It is not made, endorsed or supported by the game's publisher, developer or rights holders. The Fairly OddParents and all
related names, characters and artwork belong to their owners. It is free: if you paid for it, you were cheated. You must own the game to use it.
