<p align="center">
  <img src="assets/banner.png" alt="Avela Icons. Masaüstün için altı kıyafet. Firefox ve çöp kutusu her pakette, üstlerinde kedi ve tilki." width="100%">
</p>

<div align="center">

![Altı paket sırayla: renkli, açık, koyu, cam, ince çizgi ve kâğıt](docs/images/packs.gif)

</div>

<p align="center">
  <b>Linux masaüstün için altı simge paketi. Beğendiğini al, istersen hepsini.</b>
</p>

<p align="center">
  <a href="README.md">English</a> | <b>Türkçe</b> | <a href="README.da.md">Dansk</a>
</p>

<p align="center">
  <img alt="6 simge paketi" src="https://img.shields.io/badge/simge%20paketi-6-5a3fd8?style=flat-square&amp;labelColor=1b1a26">
  <img alt="KDE | GNOME | diğerleri" src="https://img.shields.io/badge/Linux-KDE%20%7C%20GNOME%20%7C%20diğerleri-2f6be6?style=flat-square&amp;labelColor=1b1a26">
  <img alt="288 program" src="https://img.shields.io/badge/program-288-139a80?style=flat-square&amp;labelColor=1b1a26">
  <a href="LICENSE"><img alt="GPL-3.0" src="https://img.shields.io/badge/License-GPL--3.0-e8651f?style=flat-square&amp;labelColor=1b1a26"></a>
  <a href="https://buymeacoffee.com/kalach"><img alt="Buy me a coffee" src="https://img.shields.io/badge/Buy%20me%20a%20coffee-%E2%98%95-e8395f?style=flat-square&amp;labelColor=1b1a26"></a>
</p>

<p align="center">
  <a href="#look"><kbd>&nbsp;Görünüm&nbsp;</kbd></a>&nbsp;
  <a href="#install"><kbd>&nbsp;Kurulum&nbsp;</kbd></a>&nbsp;
  <a href="#folders"><kbd>&nbsp;Klasör&nbsp;renkleri&nbsp;</kbd></a>&nbsp;
  <a href="#inside"><kbd>&nbsp;İçindekiler&nbsp;</kbd></a>&nbsp;
  <a href="#shell"><kbd>&nbsp;Avela&nbsp;Shell&nbsp;</kbd></a>&nbsp;
  <a href="#wishes"><kbd>&nbsp;İstekler&nbsp;</kbd></a>
</p>

<a id="look"></a>

## Bir göz at

<table>
<tr>
<td width="50%" valign="top">
<img src="docs/images/colour.webp" alt="Avela paketinde klasörler, dosyalar ve programlar" width="100%"><br>
<b>Avela</b><br>
Renkli; her program kendi renginde bir karede.
</td>
<td width="50%" valign="top">
<img src="docs/images/light.webp" alt="Aynı simgeler Avela Light paketinde" width="100%"><br>
<b>Avela Light</b><br>
Beyaz karelerde renkli işaretler.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="docs/images/dark.webp" alt="Aynı simgeler Avela Dark paketinde" width="100%"><br>
<b>Avela Dark</b><br>
Siyah karelerde renkli işaretler.
</td>
<td width="50%" valign="top">
<img src="docs/images/glass.webp" alt="Aynı simgeler Avela Glass paketinde" width="100%"><br>
<b>Avela Glass</b><br>
Renksiz, saydam cam. Duvar kâğıdın içinden görünür.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="docs/images/paper.webp" alt="Aynı simgeler Avela Paper paketinde" width="100%"><br>
<b>Avela Paper</b><br>
Beyaz kartondan kesilmiş gibi, karesiz.
</td>
<td width="50%" valign="top">
<img src="docs/images/line.webp" alt="Aynı simgeler Avela Fine line paketinde" width="100%"><br>
<b>Avela Fine line</b><br>
Yalnızca ince beyaz bir çizgi ve hafif bir gri.
</td>
</tr>
</table>

**Masaüstün açık mı, koyu mu?** İlk üç paket ve Paper ikisinde de iyi görünür. Glass ve Fine line beyaz ve saydamdır: koyu bir arka plan isterler, açık renkte neredeyse görünmezler.

<p align="center">
  <img src="docs/images/grounds.png" alt="Altı paketin hepsinden beş simge, solda koyu, sağda açık arka planda" width="100%">
</p>

<a id="install"></a>

## Kurulum

Terminali aç ve yapıştır:

```sh
git clone --depth 1 https://github.com/kalachbeg/avela-icons.git && avela-icons/install.sh
```

Bu komut altı paketi de ev klasörüne koyar. `git` gerekir, yönetici parolası gerekmez. Bir kısmı da yeter:

```sh
cd avela-icons
./install.sh dark glass          # yalnızca bunlar: colour light dark glass paper line
./install.sh --set light         # bunu kur ve hemen seç
```

Elle de olur: `themes` içinden bir klasörü `~/.local/share/icons` içine kopyala, örneğin `cp -a themes/Avela-Dark ~/.local/share/icons/`.

**Paketi seç**

| Masaüstü | Nerede? |
| :-- | :-- |
| **KDE Plasma** | Sistem Ayarları → Renkler ve Temalar → Simgeler |
| **GNOME** | GNOME Tweaks → Görünüm → Simgeler ya da `gsettings set org.gnome.desktop.interface icon-theme 'Avela-Colour'` |
| **Cinnamon, Xfce, MATE ve diğerleri** | ayarlardaki tema veya görünüm sayfası |

Bir program hâlâ eski simgelerini gösteriyorsa oturumu bir kez kapatıp aç.

**Güncelle ve kaldır**

```sh
git -C avela-icons pull && avela-icons/install.sh      # en yeni sürüm
avela-icons/uninstall.sh                               # paketleri geri kaldırır
```

> [!NOTE]
> Kurulum yalnızca şu altı klasöre dokunur: `Avela-Colour`, `Avela-Light`, `Avela-Dark`, `Avela-Glass`, `Avela-Paper` ve `Avela-Line`. Bu adlardan birini taşıyan, başka yerden gelmiş bir klasörün varsa kenara konur; kaldırma betiği onu geri getirir. Kullandığın paketi kaldırmadan önce başka bir simge teması seç.

<a id="folders"></a>

## Klasörler senin renginde

<p align="center">
  <img src="docs/images/folders.png" alt="Avela, Light ve Dark paketlerinde on bir renkte klasörler" width="100%">
</p>

Klasörler mor gelir. Başka bir renk için kurulumdan sonra:

```sh
./folders.py blue                # ya da sea green olive yellow orange red pink brown grey
./folders.py '#2f6be6' dark      # kendi rengin, yalnızca bir pakette
./folders.py violet              # eski hâline döner
```

Python 3 dışında bir şey gerekmez. Glass, Paper ve Fine line renksizdir. Güncellemeden sonra klasörler yeniden mor olur; komutu bir kez daha çalıştır.

<a id="inside"></a>

## İçindekiler

<p align="center">
  <img src="docs/images/kinds.png" alt="Avela paketinden klasörler, ayarlar, dosyalar, aygıtlar ve programlar, her birinden on tane" width="100%">
</p>

Her pakette aynı adlar var; paketi değiştirince hiçbir şey eksilmez:

| | Resim | Karşılık geldiği ad |
| :-- | --: | --: |
| **Programlar ve oyunlar** | 312 | 1.442 |
| **Ayarlar ve kategoriler** | 83 | 231 |
| **Klasörler ve yerler** | 82 | 153 |
| **Dosya türleri** | 90 | 661 |
| **Aygıtlar** | 50 | 117 |
| **Tepsi ve hava durumu** | 157 | 722 |
| **Düğmeler ve menüler** | 375 | 2.106 |
| **Amblemler** | 19 | 59 |

- **288 program ve oyunun** kendi resmi var. İlk satırın kalanı sözlük ya da indirme yöneticisi gibi genel simgeler.
- **Küçük boylar net.** Resimler 16, 22, 24, 32, 48 ve 192 piksel olarak hazır. Glass, Paper ve Fine line paketlerinde her programın on bir küçük boy için ayrı çizimi var; ince kenarlar böylece bozulmaz. 192 pikselin üstünde simge büyütülür ve yumuşar.
- **İnce işaretler** KDE'de senin renklerine uyar. Diğer programlarda açıkta da koyuda da okunan bir gridir.
- **Eksik olanlar**, kuruluysa Breeze ya da Adwaita'dan gelir. Burada resmi olmayan programlar kendi simgesini korur.

Bir paket 9 ile 16 MB arasında yer tutar. Bütün dosyalar hazırdır, bir şey derlemen gerekmez.

<a id="shell"></a>

## Masaüstünün tamamını ister misin?

<a href="https://github.com/kalachbeg/avela-shell"><img src="docs/images/avela-shell.png" alt="Avela Shell: grafikler, sıcaklıklar ve programlarla çubuktaki menü" width="100%"></a>

Bu simgeler **[Avela Shell](https://github.com/kalachbeg/avela-shell)** için yapıldı: çubuk, dock, launchpad, kontrol paneli, ayarlar ve duvar kâğıtları tek bir sakin tarzda, KDE Plasma'nın üstünde. Orada simgeler tek tıkla değişir, klasörler duvar kâğıdının rengine uyar.

**[→ Avela Shell'e göz at](https://github.com/kalachbeg/avela-shell)**

Yalnızca fare imleçlerini mi istiyorsun? Onların da kendi yeri var: **[Avela Pointers](https://github.com/kalachbeg/avela-pointers)**.

Avela Shell zaten kuruluysa bu depoya ihtiyacın yok. İkisi yan yana da durabilir: shell simgelerini `Avela` adlı klasörde tutar, buradaki hiçbir şey ona dokunmaz.

<a id="wishes"></a>

## İstekler, hatalar ve kendi simgelerin

- **Bir programın simgesi yok mu?** [İste](https://github.com/kalachbeg/avela-icons/issues/new?template=icon.yml). En çok, programın `.desktop` dosyasında `Icon=` satırındaki ad işe yarar.
- **Bir şey yanlış mı görünüyor?** [Bize yaz](https://github.com/kalachbeg/avela-icons/issues/new?template=bug.yml), mümkünse resimle.
- **Yalnızca adı mı farklı?** Simge burada var ama program bulamıyorsa adı bağla: paketin her `apps` klasöründe `ln -s firefox.png benim-tarayicim.png`.
- **Kendi sürümün mü?** `themes` içindeki bir klasörü kopyala, `index.theme` dosyasında `Name` satırını değiştir ve içindeki `.avela-icons` dosyasını sil. Buradaki betikler ona artık dokunmaz.

Temalar [avela-shell/icons](https://github.com/kalachbeg/avela-shell/tree/main/icons) içindeki kaynaklardan hazırlanır. Yeni bir resmin yeri orasıdır; `tools/update-from-shell.sh` onu buraya getirir, `tools/check.py` her şeyi gözden geçirir.

Simgeler ücretsiz ve öyle kalacak. Hoşuna gittiyse [bana bir kahve ısmarlayabilirsin](https://buymeacoffee.com/kalach) ☕

## Teşekkürler

| Proje | Ne için? |
| :-- | :-- |
| [Simple Icons](https://github.com/simple-icons/simple-icons) | doksan kadar programın küçük cam işaretlerinin biçimi |
| [Breeze](https://invent.kde.org/frameworks/breeze-icons) ve [Adwaita](https://gitlab.gnome.org/GNOME/adwaita-icon-theme) | kuruluysa eksikleri tamamlar; burada bulunmaz |
| [Adwaita Sans](https://gitlab.gnome.org/GNOME/adwaita-fonts) | bu sayfadaki resimlerin yazısı |

Program adları ve logoları sahiplerine aittir. Simgeler yalnızca hangi programın kastedildiğini gösterir; Avela'yı bunların hiçbiri yapmadı ya da desteklemiyor. Ayrıntılar [CREDITS.md](CREDITS.md) dosyasında.

## Lisans

[GPL-3.0-or-later](LICENSE). Kullan, değiştir, paylaş ve açık tut.

<p align="center">
  <sub>Sakin masaüstleri için 🥑 ile yapıldı. Beğendiysen bir ⭐ başkalarının da bulmasını sağlar.</sub>
</p>
