# Space Diary

NASA'nın Günün Astronomi Fotoğrafı (APOD) arşivinde gün gün gezinmek için yazdığım küçük bir Streamlit uygulaması. Bir tarih seçiyorsun, o günün fotoğrafını ve altındaki hikâyeyi okuyorsun; hoşuna gidenleri favorilere atıyorsun.

Arşiv 16 Haziran 1995'te başlıyor, yani uygulama o tarihten bugüne kadar her günü açabiliyor.

## Neler yapabiliyor

- Takvimden yıl / ay / gün seçip o günün APOD kaydını getirme
- "Önceki gün" ve "Sonraki gün" ile tek tek ilerleme
- Rastgele keşif: aralıktan rastgele bir tarih seçip görseli olan bir güne denk gelene kadar (en fazla 10 deneme) arıyor
- Favori ekleme, açma, kaldırma
- Görseli indirme ve orijinal NASA sayfasına gitme
- Arayüz dili olarak İngilizce, Türkçe ve Arapça. Arapça seçildiğinde sayfa yönü RTL'e dönüyor.

## Kurulum

Python 3.10 ile geliştirildi. Depoyu klonladıktan sonra:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

`venv\Scripts\activate` satırı Windows için. macOS veya Linux'ta `source venv/bin/activate` yazman yeterli.

API anahtarı ya da `.env` dosyası gerekmiyor, aşağıdaki sebepten dolayı.

## NASA verisi nereden geliyor

`api.nasa.gov` üzerindeki resmî APOD servisi API anahtarı istiyor; anahtarsız `DEMO_KEY` ile saatte 30 istek sınırı var ve uygulama her gün değişiminde istek attığı için bu hızlıca doluyor. Bu yüzden burada NASA'nın kendi sitesinin kullandığı WordPress JSON uç noktasını kullanıyorum:

```
https://science.nasa.gov/wp-json/wp/v2/apod-basic/{YYMMDD}
```

Tarih `YYMMDD` biçiminde gidiyor (örneğin 20 Mayıs 2001 için `010520`). Anahtar gerekmiyor ama bu uç nokta resmî olarak belgelenmiş bir servis değil; NASA tarafında bir gün değişirse tek düzeltilecek yer `nasa_api.py`.

Gelen cevap oldukça şişkin olduğu için `get_apod()` içinde sadece işime yarayan alanları ayırıyorum: başlık, tarih, açıklama, görsel adresi, medya türü ve sayfa linki.

## Dosyalar

```
app.py           arayüz, çeviriler, favori işlemleri, stil
nasa_api.py      API çağrısı ve cevabı sadeleştirme
test.py          uç noktayı terminalden hızlıca denemek için
favorites.json   favoriler (çalışma anında oluşur, git'e dahil değil)
```

`test.py` tek başına çalışıyor, uygulamayı açmadan API'nin cevap verip vermediğini görmek için:

```bash
python test.py
```

## Bilinen sınırlar

- Favoriler tek bir `favorites.json` dosyasında tutuluyor. Yani uygulama tek kullanıcı mantığıyla yazıldı; bir sunucuya koyarsan herkes aynı listeyi görür ve düzenler. Çok kullanıcılı hâle getirmek istersen oraya bir veritabanı ve oturum bazlı ayırma gerekiyor.
- İndirme butonu, Streamlit `download_button` veriyi baştan istediği için her sayfa yenilenmesinde görseli tekrar indiriyor. Yavaş bağlantıda fark ediliyor; görsel önbelleğe alınarak düzeltilebilir.
- APOD bazı günlerde video paylaşıyor. Böyle günlerde görsel alanı yerine bir uyarı ve NASA medya linki gösteriliyor.
- API cevapları `st.cache_data` ile 1 saat önbellekte tutuluyor, aynı tarihi tekrar açmak istek atmıyor.

## Not

Kişisel bir öğrenme projesi, lisans dosyası yok; kendi projelerinde serbestçe kullanabilirsin. Tüm görseller ve açıklamalar NASA'nın APOD arşivine aittir.
