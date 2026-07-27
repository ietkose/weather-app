# Weather App

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyQt5](https://img.shields.io/badge/PyQt-5-41CD52?style=for-the-badge&logo=qt&logoColor=white)](https://pypi.org/project/PyQt5/)
[![OpenWeatherMap](https://img.shields.io/badge/OpenWeatherMap-API-orange?style=for-the-badge&logo=openweathermap&logoColor=white)](https://openweathermap.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

**[Visit Project Repository / Proje Deposu](https://github.com/ietkose/weather-app)**

⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽

## 🇬🇧 ENGLISH

A modern desktop GUI application that retrieves and displays real-time weather information for any city using the **OpenWeatherMap API**. Built with Python and **PyQt5**.

---

### 🌪️ Key Features
* **Modern GUI**: Clean, styled interface built with PyQt5 and custom CSS layouts.
* **Real-Time Weather Data**: Fetches live temperature, weather descriptions, and contextual weather emojis.
* **Secure Configuration**: Utilizes `.env` files to keep API keys secure and isolated from source control.
* **Robust Error Handling**: Graceful error handling for non-existent cities, network timeouts, and invalid API requests.

---

### 🌪️ Tech Stack
* **Language:** Python 3.x
* **GUI Framework:** PyQt5
* **HTTP Requests:** `requests`
* **Environment Management:** `python-dotenv`

---

### 🌪️ Installation & Setup

To run this project, you will need a free API key from [OpenWeatherMap](https://openweathermap.org/).

#### 1. Clone the Repository
```bash
git clone [https://github.com/ietkose/weather-app.git](https://github.com/ietkose/weather-app.git)
cd weather-app
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 3. API Key Configuration
Create a file named .env in the root directory and add your API key:

Code snippet
```bash
WEATHER_API_KEY=your_api_key_here
```

#### 4. Run the App
```bash
python WeatherApp.py
```

### 🌪️ License
This project is licensed under the MIT License.

⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽

## 🇹🇷 TÜRKÇE
OpenWeatherMap API kullanılarak herhangi bir şehrin anlık hava durumu verilerini çekip gösteren modern bir masaüstü GUI uygulaması. Python ve PyQt5 kullanılarak geliştirilmiştir.

### 🌪️ Öne Çıkan Özellikler
* **Modern Arayüz:** PyQt5 ve özel CSS stilleri ile tasarlanmış temiz, kullanıcı dostu arayüz.
* **Canlı Hava Durumu Verisi:** Anlık sıcaklık, hava durumu açıklaması ve duruma özel dinamik emojiler.
* **Güvenli Yapılandırma:** API anahtarlarının kaynak koddan izole edilmesi ve güvenliği için .env yönetimi.
* **Hata Yönetimi:** Geçersiz şehir isimleri, bağlantı kesintileri ve hatalı API istekleri için gelişmiş hata yakalama mekanizmaları.

### 🌪️ Kullanılan Teknolojiler
* **Dil:** Python 3.x
* **Arayüz Kütüphanesi:** PyQt5
* **HTTP İstekleri:** requests
* **Ortam Değişkeni Yönetimi:** python-dotenv

### 🌪️ Kurulum ve Çalıştırma
Bu projeyi çalıştırmak için OpenWeatherMap üzerinden ücretsiz bir API anahtarı almanız gerekmektedir.

#### 1. Depoyu Klonlayın
```bash
git clone [https://github.com/ietkose/weather-app.git](https://github.com/ietkose/weather-app.git)
cd weather-app
```

#### 2. Gerekli Bağımlılıkları Yükleyin
```bash
pip install -r requirements.txt
```

#### 3. API Anahtarı Yapılandırması
Ana dizinde .env adında bir dosya oluşturun ve API anahtarınızı ekleyin:

Kod snippet'i
```bash
WEATHER_API_KEY=api_anahtariniz_buraya
```

#### 4. Uygulamayı Başlatın
```bash
python WeatherApp.py
```

### 🌪️ Lisans
Bu proje MIT lisansı altında lisanslanmıştır.

⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽⧽

<img width="502" height="677" alt="Ekran görüntüsü 2026-07-27 125058" src="https://github.com/user-attachments/assets/20b757bf-4734-45ce-92d1-cf35fe18447b" />
