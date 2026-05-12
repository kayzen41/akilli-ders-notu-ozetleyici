# 📚 Akıllı Ders Notu Özetleyici

PDF ders notlarını analiz eden, kısa özet çıkaran, ana kavramları listeleyen ve quiz soruları üreten Streamlit tabanlı uygulama.

Bu sürümde iki çalışma modu vardır:

1. **Demo (API yok):** API key, kredi veya internet gerekmeden basit metin analiziyle çalışır.
2. **OpenAI API:** Daha kaliteli özet ve quiz üretimi için OpenAI API kullanır.

## Özellikler

- PDF yükleme
- PDF metni çıkarma
- API'siz demo analiz modu
- OpenAI API ile gelişmiş analiz modu
- Kısa özet üretme
- Madde madde detaylı özet üretme
- Ana kavramları açıklamalarıyla çıkarma
- Çoktan seçmeli quiz soruları üretme
- Markdown ve JSON olarak dışa aktarma

## Teknolojiler

- Python
- Streamlit
- PyMuPDF
- OpenAI Python SDK
- Pydantic

## Kurulum

Projeyi klonla veya dosyaları indir:

```bash
git clone https://github.com/kullanici-adin/akilli-ders-notu-ozetleyici.git
cd akilli-ders-notu-ozetleyici
```

Sanal ortam oluştur:

```bash
python -m venv .venv
```

Windows'ta `python` komutu çalışmazsa:

```powershell
py -m venv .venv
```

Sanal ortamı aktif et:

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

Aktivasyon engellenirse:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

Gereksinimleri yükle:

```bash
pip install -r requirements.txt
```

## API'siz Demo Modu ile Çalıştırma

API key veya kredi eklemeden doğrudan çalıştırabilirsin:

```bash
streamlit run app.py
```

Windows'ta en garantili komut:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Uygulama açılınca sol menüden **Demo (API yok)** seçili kalsın. PDF yükleyip **Özet ve quiz üret** butonuna bas.

## OpenAI API Modu

Daha kaliteli sonuç almak için `.env.example` dosyasını `.env` olarak kopyala:

```bash
cp .env.example .env
```

Windows PowerShell için:

```powershell
Copy-Item .env.example .env
```

`.env` dosyasını aç:

```powershell
notepad .env
```

API anahtarını ekle:

```env
OPENAI_API_KEY=sk-proj-buraya_kendi_keyin_gelecek
OPENAI_MODEL=gpt-4.1-mini
```

Sonra uygulamada sol menüden **OpenAI API** modunu seç.

> Not: ChatGPT Plus/Pro aboneliği API kredisi yerine geçmez. OpenAI API için ayrıca platform hesabında kredi/billing gerekir.

## GitHub'a Yükleme

Yeni repo oluşturduktan sonra terminalde şu komutları çalıştır:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/kullanici-adin/akilli-ders-notu-ozetleyici.git
git push -u origin main
```

> `.env` dosyası `.gitignore` içinde olduğu için GitHub'a yüklenmez. API anahtarını asla public repoya koyma.

## Proje Yapısı

```text
akilli-ders-notu-ozetleyici/
├── app.py
├── models.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── LICENSE
└── services/
    ├── ai_analyzer.py
    ├── demo_analyzer.py
    ├── exporter.py
    └── pdf_reader.py
```

## Geliştirme Fikirleri

- OCR desteği ekleme
- Flashcard üretme
- Öğrenci cevaplarını değerlendirme
- Konuya göre çalışma planı oluşturma
- Kullanıcı hesabı ve geçmiş analizler
- PDF olarak rapor indirme
