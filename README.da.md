<p align="center">
  <img src="assets/banner.png" alt="Avela Icons. Seks sæt tøj til dit skrivebord. Firefox og papirkurven i hver pakke, med en kat og en ræv ovenpå." width="100%">
</p>

<div align="center">

![De seks pakker efter hinanden: i farver, lys, mørk, glas, fin streg og papir](docs/images/packs.gif)

</div>

<p align="center">
  <b>Seks ikonpakker til dit Linux-skrivebord. Tag den, du kan lide, eller dem alle.</b>
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.tr.md">Türkçe</a> | <b>Dansk</b>
</p>

<p align="center">
  <img alt="6 ikonpakker" src="https://img.shields.io/badge/ikonpakker-6-5a3fd8?style=flat-square&amp;labelColor=1b1a26">
  <img alt="KDE | GNOME | flere" src="https://img.shields.io/badge/Linux-KDE%20%7C%20GNOME%20%7C%20flere-2f6be6?style=flat-square&amp;labelColor=1b1a26">
  <img alt="288 programmer" src="https://img.shields.io/badge/programmer-288-139a80?style=flat-square&amp;labelColor=1b1a26">
  <a href="LICENSE"><img alt="GPL-3.0" src="https://img.shields.io/badge/License-GPL--3.0-e8651f?style=flat-square&amp;labelColor=1b1a26"></a>
  <a href="https://buymeacoffee.com/kalach"><img alt="Buy me a coffee" src="https://img.shields.io/badge/Buy%20me%20a%20coffee-%E2%98%95-e8395f?style=flat-square&amp;labelColor=1b1a26"></a>
</p>

<p align="center">
  <a href="#look"><kbd>&nbsp;Udseende&nbsp;</kbd></a>&nbsp;
  <a href="#install"><kbd>&nbsp;Installation&nbsp;</kbd></a>&nbsp;
  <a href="#folders"><kbd>&nbsp;Mappefarver&nbsp;</kbd></a>&nbsp;
  <a href="#inside"><kbd>&nbsp;Indhold&nbsp;</kbd></a>&nbsp;
  <a href="#shell"><kbd>&nbsp;Avela&nbsp;Shell&nbsp;</kbd></a>&nbsp;
  <a href="#wishes"><kbd>&nbsp;Ønsker&nbsp;</kbd></a>
</p>

<a id="look"></a>

## Tag et kig

<table>
<tr>
<td width="50%" valign="top">
<img src="docs/images/colour.webp" alt="Mapper, filer og programmer i pakken Avela" width="100%"><br>
<b>Avela</b><br>
I fuld farve, hvert program på en flise i sin egen farve.
</td>
<td width="50%" valign="top">
<img src="docs/images/light.webp" alt="De samme ikoner i pakken Avela Light" width="100%"><br>
<b>Avela Light</b><br>
Farverige tegn på hvide fliser.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="docs/images/dark.webp" alt="De samme ikoner i pakken Avela Dark" width="100%"><br>
<b>Avela Dark</b><br>
Farverige tegn på sorte fliser.
</td>
<td width="50%" valign="top">
<img src="docs/images/glass.webp" alt="De samme ikoner i pakken Avela Glass" width="100%"><br>
<b>Avela Glass</b><br>
Klart glas uden farve. Baggrunden ses igennem.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="docs/images/paper.webp" alt="De samme ikoner i pakken Avela Paper" width="100%"><br>
<b>Avela Paper</b><br>
Klippet ud af hvidt karton, uden flise.
</td>
<td width="50%" valign="top">
<img src="docs/images/line.webp" alt="De samme ikoner i pakken Avela Fine line" width="100%"><br>
<b>Avela Fine line</b><br>
Kun en fin hvid streg og et strejf af gråt.
</td>
</tr>
</table>

**Lyst eller mørkt skrivebord?** De første tre og Paper virker på begge. Glass og Fine line er hvide og gennemsigtige: de skal have en mørk baggrund, på en lys ser du dem næsten ikke.

<p align="center">
  <img src="docs/images/grounds.png" alt="Fem ikoner fra alle seks pakker, på mørk baggrund til venstre og på lys til højre" width="100%">
</p>

<a id="install"></a>

## Installation

Åbn en terminal, og indsæt:

```sh
git clone --depth 1 https://github.com/kalachbeg/avela-icons.git && avela-icons/install.sh
```

Det lægger alle seks pakker i din hjemmemappe. Du skal bruge `git`, men ingen administratoradgangskode. En del er også nok:

```sh
cd avela-icons
./install.sh dark glass          # kun disse: colour light dark glass paper line
./install.sh --set light         # denne, og vælg den med det samme
```

Du kan også gøre det i hånden: kopiér en mappe fra `themes` til `~/.local/share/icons`, for eksempel med `cp -a themes/Avela-Dark ~/.local/share/icons/`.

**Vælg en pakke**

| Skrivebord | Hvor |
| :-- | :-- |
| **KDE Plasma** | Systemindstillinger → Farver og temaer → Ikoner |
| **GNOME** | GNOME Tweaks → Udseende → Ikoner, eller `gsettings set org.gnome.desktop.interface icon-theme 'Avela-Colour'` |
| **Cinnamon, Xfce, MATE og andre** | siden med temaer eller udseende i indstillingerne |

Viser et program stadig sine gamle ikoner, så log ud og ind én gang.

**Opdatér og fjern**

```sh
git -C avela-icons pull && avela-icons/install.sh      # den nyeste version
avela-icons/uninstall.sh                               # fjerner pakkerne igen
```

> [!NOTE]
> Installationen rører kun de seks mapper `Avela-Colour`, `Avela-Light`, `Avela-Dark`, `Avela-Glass`, `Avela-Paper` og `Avela-Line`. Har du en mappe med et af de navne et andet sted fra, bliver den lagt til side, og afinstallationen henter den tilbage. Vælg et andet ikontema, før du fjerner det, du bruger.

<a id="folders"></a>

## Mapper i din farve

<p align="center">
  <img src="docs/images/folders.png" alt="Mapper i elleve farver i pakkerne Avela, Light og Dark" width="100%">
</p>

Mapperne er violette fra start. Vil du have en anden farve, så kør dette efter installationen:

```sh
./folders.py blue                # eller sea green olive yellow orange red pink brown grey
./folders.py '#2f6be6' dark      # din egen farve, kun i én pakke
./folders.py violet              # tilbage igen
```

Det kræver kun Python 3. Glass, Paper og Fine line har ingen farve. Efter en opdatering er mapperne violette igen, så kør det en gang til.

<a id="inside"></a>

## Indhold

<p align="center">
  <img src="docs/images/kinds.png" alt="Mapper, indstillinger, filer, enheder og programmer i pakken Avela, ti af hver" width="100%">
</p>

Alle pakker har de samme navne, så du kan skifte pakke, uden at noget mangler:

| | Billeder | Navne, de svarer til |
| :-- | --: | --: |
| **Programmer og spil** | 312 | 1.442 |
| **Indstillinger og kategorier** | 83 | 231 |
| **Mapper og steder** | 82 | 153 |
| **Filtyper** | 90 | 661 |
| **Enheder** | 50 | 117 |
| **Statusområde og vejr** | 157 | 722 |
| **Knapper og menuer** | 375 | 2.106 |
| **Emblemer** | 19 | 59 |

- **288 programmer og spil** har deres eget billede. Resten af første række er generelle, for eksempel en ordbog og et program til download.
- **Små størrelser er skarpe.** Billederne ligger klar i 16, 22, 24, 32, 48 og 192 pixel. Glass, Paper og Fine line har en særskilt tegning af hvert program til elleve små størrelser, så de tynde kanter holder. Over 192 pixel bliver et ikon forstørret og mere blødt.
- **Tynde tegn følger dine farver** i KDE. I andre programmer er de grå og kan læses på både lyst og mørkt.
- **Det, der mangler,** kommer fra Breeze eller Adwaita, hvis du har dem. Programmer uden billede her beholder deres eget ikon.

En pakke fylder 9 til 16 MB. Alle filer er klar til brug, intet skal bygges.

<a id="shell"></a>

## Vil du have hele skrivebordet?

<a href="https://github.com/kalachbeg/avela-shell"><img src="docs/images/avela-shell.png" alt="Avela Shell: bjælken med sin menu, grafer, temperaturer og programmer" width="100%"></a>

Ikonerne blev lavet til **[Avela Shell](https://github.com/kalachbeg/avela-shell)**: bjælke, dock, launchpad, kontrolpanel, indstillinger og baggrunde i én rolig stil, oven på KDE Plasma. Dér skifter ikonerne med ét klik, og mapperne følger farven i din baggrund.

**[→ Se Avela Shell](https://github.com/kalachbeg/avela-shell)**

Kun musemarkørerne? De har også deres eget sted: **[Avela Pointers](https://github.com/kalachbeg/avela-pointers)**.

Har du allerede Avela Shell, behøver du ikke dette. Begge kan ligge side om side: Avela Shell har sine ikoner i en mappe, der hedder `Avela`, og den rører intet her.

<a id="wishes"></a>

## Ønsker, fejl og dine egne ikoner

- **Mangler et program et ikon?** [Bed om det](https://github.com/kalachbeg/avela-icons/issues/new?template=icon.yml). Navnet efter `Icon=` i programmets `.desktop`-fil hjælper mest.
- **Ser noget forkert ud?** [Sig til](https://github.com/kalachbeg/avela-icons/issues/new?template=bug.yml), gerne med et billede.
- **Kun et andet navn?** Findes ikonet her, men programmet finder det ikke, så lav et link i hver `apps`-mappe i pakken: `ln -s firefox.png min-browser.png`.
- **Din egen udgave?** Kopiér en mappe i `themes`, ret `Name` i dens `index.theme`, og slet filen `.avela-icons` i den. Så lader scripterne her den være.

Temaerne bliver lavet af kilderne i [avela-shell/icons](https://github.com/kalachbeg/avela-shell/tree/main/icons). Et nyt billede hører til dér; `tools/update-from-shell.sh` henter det hertil, og `tools/check.py` ser det hele efter.

Ikonerne er gratis og bliver ved med at være det. Er du glad for dem, kan du [give en kop kaffe](https://buymeacoffee.com/kalach) ☕

## Tak til

| Projekt | Bruges til |
| :-- | :-- |
| [Simple Icons](https://github.com/simple-icons/simple-icons) | formen på de små glastegn for omkring halvfems programmer |
| [Breeze](https://invent.kde.org/frameworks/breeze-icons) og [Adwaita](https://gitlab.gnome.org/GNOME/adwaita-icon-theme) | udfylder hullerne, hvis du har dem installeret; følger ikke med |
| [Adwaita Sans](https://gitlab.gnome.org/GNOME/adwaita-fonts) | skriften i billederne på denne side |

Programmernes navne og logoer tilhører deres ejere. Ikonerne viser kun, hvilket program der er tale om; Avela er ikke lavet eller godkendt af nogen af dem. Mere i [CREDITS.md](CREDITS.md).

## Licens

[GPL-3.0-or-later](LICENSE). Brug det, ret i det, del det, og hold det åbent.

<p align="center">
  <sub>Lavet med 🥑 til rolige skriveborde. Kan du lide det, hjælper en ⭐ andre med at finde det.</sub>
</p>
