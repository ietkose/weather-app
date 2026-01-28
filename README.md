# PyQt5 Weather App 🌪️

A desktop GUI application that retrieves and displays real-time weather information for any city using the **OpenWeatherMap API**. Built with Python and **PyQt5**.

## Features

* **Modern GUI:** Clean interface designed with PyQt5 and CSS styling.
* **Real-time Data:** Fetches live temperature, weather description, and emojis.
* **Error Handling:** Robust handling for invalid city names, API errors, and connection issues.
* **Environment Security:** Uses `.env` file to securely manage API keys.

## Installation & Setup

To run this project, you need to get a free API key from OpenWeatherMap.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/ietkose/weather-app.git
    cd weather-app
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **API Key Configuration:**
    * Create a file named `.env` in the root folder.
    * Add your API key inside it like this:
      ```text
      WEATHER_API_KEY=your_api_key_here
      ```

4.  **Run the App:**
    ```bash
    python WeatherApp.py
    ```

## 📸 Usage

1. Enter a city name (e.g., "London", "Istanbul").
2. Click "Get Weather".
3. View the temperature and condition instantly.

## 👨‍💻 Tech Stack

* **Language:** Python 3.x
* **GUI Framework:** PyQt5
* **HTTP Requests:** `requests` library
* **Config Management:** `python-dotenv`