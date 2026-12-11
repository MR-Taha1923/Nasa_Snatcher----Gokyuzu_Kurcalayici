[English](#english) | [Türkçe](#türkçe)
# Nasa_Snatcher----Gokyuzu_Kurcalayici
An app that puts NASA's HORIZONS API into a clean, simple GUI Equipped with an 3d Orbital drawer

With this sleek tkinter app, you can calculate and draw planets, comets, and spacecraft trajectories, and get information about them. It uses NASA's Horizons API and has native Turkish support.

## Usage
1-**Loading** This app has over 1.6 million objects, but loading them from the internet is not a fast solution. Because of this, we have 2 modes: Fast and All. Fast loads major bodies and spacecraft. All loads the small comets, asteroids, etc. into a .txt file so you can access them faster next time. After loading, hit Enter in the search bar and you can browse—or search, of course—the IDs of objects.

2-**Inputs and Controls** You can select the ephemeris type, the ID of your target, and the ID of your center. The center must be written in **500@CenterID** format.
You can set the start and end dates, and add steps in "1s, 1m, 1d, 1y" format. 

3-**Output and Drawing** Click "Get..." to receive the calculations. You will find the info about the object on top, followed by the orbital data. Now get to the cool part: drawing. **After you click "Get..."**, you will receive an interactive 3D orbit drawing made with Matplotlib. You can click on the orbit to receive the time and distance of the object at that position. Pretty cool, I think—isn't it?

## Features
- **Object search & filtering:** Loads major bodies (`MB` / `SB`) at startup and supports searching/filtering by name or ID.
- **Asteroid catalog cache:** Downloads asteroid entries (`sb-kind=a`) from JPL SBDB and caches them locally in `kayalar.txt` for faster future startups.
- **Horizons ephemeris queries:** Supports `VECTORS`, `ELEMENTS` (`Kepler`), `OBSERVER`, `APPROACH`, or disabling ephemeris generation (`NO`), with customizable start/stop dates, step size, target ID, and center (`500@ID`).
- **Interactive 3D vector plot:** Plots 3D coordinates from `$$SOE` / `$$EOE` vector output and lets you click along the trajectory line to inspect the timestamp and distance (`RG`).




## Türkçe
## Kullanım

1. **Yükleme (`Mod: Hızlı` / `Mod: Tümü`)**
   - Katalog **1,6 milyondan fazla** gökcismini kapsar. Açılışta beklememek için iki mod bulunur:
     - **Hızlı (`Mod: Hızlı`):** Başlangıçta yalnızca büyük gökcisimlerini (`MB`) ve uzay araçlarını (`SB`) yükler.
     - **Tümü (`Mod: Tümü`):** Küçük gökcisimlerini ve asteroitleri indirerek sonraki açılışlarda çok daha hızlı erişim için yerel `kayalar.txt` dosyasına kaydeder.
   - Yükleme bittikten sonra arama çubuğuna tıklayıp **Enter** tuşuna basarak (veya isim/ID yazarak) nesneler arasında gezinebilirsiniz.

2. **Girdiler ve Kontroller**
   - **Efemeris türünü** seçin (`Vektörler`, `Kepler`, `Gözlemci`, `Yaklaşım` veya `Yok`).
   - **Hedef ID** ve **Merkez ID** bilgilerini girin (merkez **`500@MerkezID`** biçiminde yazılmalıdır, örn. `500@399`).
   - **Başlangıç tarihi**, **bitiş tarihi** ve **adım aralığını** (`1s`, `1m`, `1d`, `1y` vb.) ayarlayın.

3. **Çıktı ve Etkileşimli 3B Çizim**
   - Hesaplamaları almak için **`Getir...`** butonuna tıklayın. Üst kısımda nesne bilgileri, altında ise yörünge/efemeris verileri listelenir.
   - Vektör sorgularında **`Çiz- Sadece Vektörler`** butonuna tıklayarak **Matplotlib** ile oluşturulan etkileşimli 3B yörünge grafiğini açabilirsiniz. Yörünge çizgisi üzerine tıklayarak nesnenin o konumdaki tarihini ve merkeze olan uzaklığını (`RG`) görebilirsiniz.

## Özellikler

- **Canlı Arama ve Filtreleme:** 1,6 milyondan fazla nesneyi isim veya ID ile anında filtreleme.
- **Yerel Asteroit Önbelleği:** JPL SBDB üzerinden `sb-kind=a` kayıtlarını indirip `kayalar.txt` dosyasında saklama.
- **Kapsamlı Horizons Efemeris Desteği:** Özelleştirilebilir tarih ve adım aralığıyla `VECTORS`, `ELEMENTS` (`Kepler`), `OBSERVER`, `APPROACH` veya yalnızca bilgi (`Yok`) sorguları.
- **Etkileşimli 3B Yörünge Görüntüleyici:** `$$SOE` / `$$EOE` vektör verilerini 3B uzayda çizme ve çizgi üzerinde tıklanan noktanın zaman/uzaklık bilgisini gösterme.


## Requirements
- Python 3.x (`tkinter` is usually included with standard Python installations)
- `requests`
- `matplotlib`

Install the third-party dependencies:

```bash
pip install requests matplotlib
