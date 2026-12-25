# Open-source parts of this port

**This program contains libraries under the GNU Lesser General Public License (LGPL): vitaGL, vitaShaRK and pthread-embedded.**
Their source, and everything needed to relink the program with a changed version of them, is in `fairy-vita-0.9.0-relink-kit.zip` on the
[release page](https://github.com/notloogi/fairy-vita/releases/tag/v0.9.0). You may modify the program for your own use and reverse engineer it to debug
such changes, as the LGPL asks.

| Part | Version | Licence | Changes |
|---|---|---|---|
| [vitaGL](https://github.com/Rinnegatamante/vitaGL) | `a85cb8d` | LGPL-3.0, `LGPL-3.0.txt` and `GPL-3.0.txt` | `vitaGL-changes.patch` |
| [vitaShaRK](https://github.com/Rinnegatamante/vitaShaRK) | `df24065` | LGPL-3.0, the same texts | none |
| [pthread-embedded](https://github.com/vitasdk/pthread-embedded) (part of VitaSDK) | `11d2e57` | LGPL-2.1, `pthread-embedded.txt` and `LGPL-2.1.txt` | none |
| [xboxrecomp](https://github.com/sp00nznet/xboxrecomp) runtime | `e71693b`, through DestroyAllHumans2-Vita | MIT, `xboxrecomp-MIT.txt` | yes |
| [DestroyAllHumans2-Vita](https://github.com/arielxflores/DestroyAllHumans2-Vita) port code | `e5d6f2c` | MIT, `DestroyAllHumans2-Vita-MIT.txt` | yes |
| [math-neon](https://github.com/Rinnegatamante/math-neon) | `0faab81` | MIT, `math-neon-MIT.txt` | none |
| [newlib](https://github.com/vitasdk/newlib) (part of VitaSDK) | `64aa7aa` | BSD and similar, `newlib.txt` | none |
| GCC runtime libraries (part of VitaSDK) | | GPL-3.0 with the GCC Runtime Library Exception | none |
| [taiHEN](https://github.com/yifanlu/taiHEN) interface (part of VitaSDK) | | MIT, `taiHEN-MIT.txt` | none |
| [DejaVu Sans](https://dejavu-fonts.github.io/), as a bitmap in the start-up messages | | `DejaVu-fonts.txt` | |

The runtime's pixel combiner code follows the one in [xemu](https://github.com/xemu-project/xemu); its source is in the relink kit as well.

The port also uses these when they are installed on the Vita; they are not part of the download: [kubridge](https://github.com/bythos14/kubridge) and
`libshacccg.suprx`.

These licences cover the parts named, not the game.
