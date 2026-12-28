<p align="center">
  <img src="assets/banner.png" alt="Avela Icons. Six outfits for your desktop. Firefox and the bin in every pack, with a cat and a fox on top." width="100%">
</p>

<div align="center">

![The six packs one after the other: in colour, light, dark, glass, fine line and paper](docs/images/packs.gif)

</div>

<p align="center">
  <b>Six icon packs for your Linux desktop. Take the one you like, or all of them.</b>
</p>

<p align="center">
  <b>English</b> | <a href="README.tr.md">Türkçe</a> | <a href="README.da.md">Dansk</a>
</p>

<p align="center">
  <img alt="6 icon packs" src="https://img.shields.io/badge/icon%20packs-6-5a3fd8?style=flat-square&amp;labelColor=1b1a26">
  <img alt="KDE | GNOME | more" src="https://img.shields.io/badge/Linux-KDE%20%7C%20GNOME%20%7C%20more-2f6be6?style=flat-square&amp;labelColor=1b1a26">
  <img alt="288 programs" src="https://img.shields.io/badge/programs-288-139a80?style=flat-square&amp;labelColor=1b1a26">
  <a href="LICENSE"><img alt="GPL-3.0" src="https://img.shields.io/badge/License-GPL--3.0-e8651f?style=flat-square&amp;labelColor=1b1a26"></a>
  <a href="https://buymeacoffee.com/kalach"><img alt="Buy me a coffee" src="https://img.shields.io/badge/Buy%20me%20a%20coffee-%E2%98%95-e8395f?style=flat-square&amp;labelColor=1b1a26"></a>
</p>

<p align="center">
  <a href="#look"><kbd>&nbsp;Look&nbsp;</kbd></a>&nbsp;
  <a href="#install"><kbd>&nbsp;Install&nbsp;</kbd></a>&nbsp;
  <a href="#folders"><kbd>&nbsp;Folder&nbsp;colours&nbsp;</kbd></a>&nbsp;
  <a href="#inside"><kbd>&nbsp;What&nbsp;is&nbsp;inside&nbsp;</kbd></a>&nbsp;
  <a href="#shell"><kbd>&nbsp;Avela&nbsp;Shell&nbsp;</kbd></a>&nbsp;
  <a href="#wishes"><kbd>&nbsp;Wishes&nbsp;</kbd></a>
</p>

<a id="look"></a>

## Have a look

<table>
<tr>
<td width="50%" valign="top">
<img src="docs/images/colour.webp" alt="Folders, files and programs in the pack Avela" width="100%"><br>
<b>Avela</b><br>
In full colour, every program on a tile of its own colour.
</td>
<td width="50%" valign="top">
<img src="docs/images/light.webp" alt="The same icons in the pack Avela Light" width="100%"><br>
<b>Avela Light</b><br>
Colourful signs on white tiles.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="docs/images/dark.webp" alt="The same icons in the pack Avela Dark" width="100%"><br>
<b>Avela Dark</b><br>
Colourful signs on black tiles.
</td>
<td width="50%" valign="top">
<img src="docs/images/glass.webp" alt="The same icons in the pack Avela Glass" width="100%"><br>
<b>Avela Glass</b><br>
Clear glass without colour. Your wallpaper shows through.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="docs/images/paper.webp" alt="The same icons in the pack Avela Paper" width="100%"><br>
<b>Avela Paper</b><br>
Cut out of white card, without a tile.
</td>
<td width="50%" valign="top">
<img src="docs/images/line.webp" alt="The same icons in the pack Avela Fine line" width="100%"><br>
<b>Avela Fine line</b><br>
Only a fine white outline and a breath of grey.
</td>
</tr>
</table>

**Light or dark desktop?** The first three and Paper work on both. Glass and Fine line are white and see-through: they need a dark background, on a light one you hardly see them.

<p align="center">
  <img src="docs/images/grounds.png" alt="Five icons of all six packs, on a dark background on the left and on a light one on the right" width="100%">
</p>

<a id="install"></a>

## Install

Open a terminal and paste:

```sh
git clone --depth 1 https://github.com/kalachbeg/avela-icons.git && avela-icons/install.sh
```

This puts all six packs into your home folder. You need `git`, and no administrator password. A part is enough, too:

```sh
cd avela-icons
./install.sh dark glass          # only these: colour light dark glass paper line
./install.sh --set light         # this one, and choose it at once
```

You can also do it by hand: copy a folder from `themes` to `~/.local/share/icons`, for example with `cp -a themes/Avela-Dark ~/.local/share/icons/`.

**Choose a pack**

| Desktop | Where |
| :-- | :-- |
| **KDE Plasma** | System Settings → Colors & Themes → Icons |
| **GNOME** | GNOME Tweaks → Appearance → Icons, or `gsettings set org.gnome.desktop.interface icon-theme 'Avela-Colour'` |
| **Cinnamon, Xfce, MATE and others** | the page for themes or appearance in the settings |

If a program still shows its old icons, log out and in once.

**Update and remove**

```sh
git -C avela-icons pull && avela-icons/install.sh      # the newest version
avela-icons/uninstall.sh                               # takes the packs away again
```

> [!NOTE]
> The installer only touches the six folders `Avela-Colour`, `Avela-Light`, `Avela-Dark`, `Avela-Glass`, `Avela-Paper` and `Avela-Line`. If you have a folder with one of these names from somewhere else, it is put aside, and the uninstaller brings it back. Choose another icon theme before you remove the one you use.

<a id="folders"></a>

## Folders in your colour

<p align="center">
  <img src="docs/images/folders.png" alt="Folders in eleven colours, in the packs Avela, Light and Dark" width="100%">
</p>

The folders come in violet. For another colour, after the installation:

```sh
./folders.py blue                # or sea green olive yellow orange red pink brown grey
./folders.py '#2f6be6' dark      # your own colour, only in one pack
./folders.py violet              # back again
```

It needs nothing but Python 3. Glass, Paper and Fine line have no colour. After an update the folders are violet again, so run it once more.

<a id="inside"></a>

## What is inside

<p align="center">
  <img src="docs/images/kinds.png" alt="Folders, settings, files, devices and programs of the pack Avela, ten of each" width="100%">
</p>

Every pack has the same names, so you can change the pack and nothing goes missing:

| | Pictures | Names they answer to |
| :-- | --: | --: |
| **Programs and games** | 312 | 1,442 |
| **Settings and categories** | 83 | 231 |
| **Folders and places** | 82 | 153 |
| **File types** | 90 | 661 |
| **Devices** | 50 | 117 |
| **Tray and weather** | 157 | 722 |
| **Buttons and menus** | 375 | 2,106 |
| **Emblems** | 19 | 59 |

- **288 programs and games** have a picture of their own. The rest of the first row are general ones, such as a dictionary or a download manager.
- **Small sizes are sharp.** The pictures are ready at 16, 22, 24, 32, 48 and 192 pixels. Glass, Paper and Fine line have a separate drawing of each program for eleven small sizes, so that the thin edges stay whole. Above 192 pixels an icon is enlarged and gets softer.
- **Thin signs follow your colours** in KDE. In other programs they are a grey that can be read on light and dark.
- **What is missing** comes from Breeze or Adwaita, if you have them. Programs without a picture here keep their own icon.

One pack takes 9 to 16 MB. Every file is ready to use, nothing has to be built.

<a id="shell"></a>

## Want the whole desktop?

<a href="https://github.com/kalachbeg/avela-shell"><img src="docs/images/avela-shell.png" alt="Avela Shell: the bar with its menu, graphs, temperatures and programs" width="100%"></a>

These icons were made for **[Avela Shell](https://github.com/kalachbeg/avela-shell)**: bar, dock, launchpad, control panel, settings and wallpapers in one calm style, on top of KDE Plasma. There the icons change with one click, and the folders follow the colour of your wallpaper.

**[→ Have a look at Avela Shell](https://github.com/kalachbeg/avela-shell)**

Only the mouse pointers? They have a home of their own as well: **[Avela Pointers](https://github.com/kalachbeg/avela-pointers)**.

If you have Avela Shell already, you do not need this repository. Both can live side by side: the shell keeps its icons in a folder called `Avela`, which nothing here touches.

<a id="wishes"></a>

## Wishes, mistakes and your own icons

- **A program has no icon here?** [Ask for it](https://github.com/kalachbeg/avela-icons/issues/new?template=icon.yml). The name in its `.desktop` file, behind `Icon=`, helps most.
- **Something looks wrong?** [Tell us](https://github.com/kalachbeg/avela-icons/issues/new?template=bug.yml), best with a picture.
- **Only another name?** If a program has an icon here but does not find it, link the name: `ln -s firefox.png my-browser.png` in each `apps` folder of the pack.
- **Your own version?** Copy a folder in `themes`, change `Name` in its `index.theme` and delete the file `.avela-icons` in it. Then the scripts here leave it alone.

The themes are made from the sources in [avela-shell/icons](https://github.com/kalachbeg/avela-shell/tree/main/icons). A new picture belongs there; `tools/update-from-shell.sh` brings it here and `tools/check.py` looks everything over.

The icons are free and stay free. If you enjoy them, you can [buy me a coffee](https://buymeacoffee.com/kalach) ☕

## Credits

| Project | Used for |
| :-- | :-- |
| [Simple Icons](https://github.com/simple-icons/simple-icons) | shapes of the small glass signs of about ninety programs |
| [Breeze](https://invent.kde.org/frameworks/breeze-icons) and [Adwaita](https://gitlab.gnome.org/GNOME/adwaita-icon-theme) | fill the gaps, if you have them installed; not included |
| [Adwaita Sans](https://gitlab.gnome.org/GNOME/adwaita-fonts) | lettering in the pictures on this page |

Names and logos of programs belong to their owners. The icons only show which program is meant; Avela is not made or endorsed by any of them. More in [CREDITS.md](CREDITS.md).

## License

[GPL-3.0-or-later](LICENSE). Use it, change it, share it, and keep it open.

<p align="center">
  <sub>Made with 🥑 for calm desktops. If you like it, a ⭐ helps others find it.</sub>
</p>
