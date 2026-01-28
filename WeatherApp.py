import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

import os
from dotenv import load_dotenv 

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 200, 500, 400)
        self.city_label = QLabel("Enter a city name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel(self) # like 35°C
        self.emoji_label = QLabel(self) # like 🌞
        self.description_label = QLabel(self) # like Sunny
        self.initUI()

    def initUI(self):
        self.setWindowTitle("My Weather App")

        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QWidget {
                background-color: #f0f0f0; 
            }

            QLabel, QPushButton {
                font-family: "Segoe UI", Tahoma, Verdana, sans-serif;
                margin: 10px;
                padding: 5px; 
                border-style: solid;
                border-width: 2px; 
                border-color: #333333; 
                border-radius: 10px; 
                background-color: white; 
            }
                        
            QLabel#city_label {
                font-size: 30px;
                font-weight: bold;
                border: none; 
                background-color: transparent;
            }
                        
            QLineEdit#city_input {
                font-size: 30px;
                border-style: solid;
                border-width: 3px;
                border-color: #0078d7; 
                border-radius: 15px;
                padding: 5px 10px;
                font-family: "Segoe UI", Tahoma, Verdana, sans-serif;
            }
            
            QLineEdit#city_input:focus {
                background-color: #e6f7ff; 
            }
                        
            QPushButton#weather_button {
                font-size: 25px;
                font-weight: bold;
                background-color: #0078d7;
                color: white;
                border-radius: 10px;
            }

            QPushButton#weather_button:hover {
                background-color: #005a9e; 
            }
                        
            QLabel#temperature_label {
                font-size: 75px;
                font-weight: bold;
                color: #ff4500; 
                border: none; 
                background-color: transparent;
            }
                        
            QLabel#emoji_label {
                font-size: 100px;
                border: none;
                background-color: transparent;
            }
                        
            QLabel#description_label {
                font-size: 40px;
                border: none;
                background-color: transparent;
                color: #555;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)
    
    load_dotenv()
    def get_weather(self):
        api_key = os.getenv("WEATHER_API_KEY") 
        # I try to keep my key api safe
    
        city = self.city_input.text()

        if not api_key:
            print("Hata: API Key bulunamadı!")
            return

        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        # I get the data

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            if data["cod"] == 200:
                self.display_weather(data)
                
        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbitten:\nAccess is denied")
                case 404:
                    self.display_error("Not found:\nCity not found")
                case 500:
                    self.display_error("Internal server error:\nPlease try again later")
                case 502:
                    self.display_error("Bad gateway:\nInvalid response from the server")
                case 503:
                    self.display_error("Service Unavailable:\nServer is down")
                case 504:
                    self.display_error("Gateway time-out:\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occured:\n{http_error}")
        except requests.exceptions.ConnectionError:
            self.display_error("Connection error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout error:\nThe request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects:\nCheck your URL")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request error:\n{req_error}")

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 30px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data):
        self.temperature_label.setStyleSheet("font-size: 75px;")
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        temperature_f = (temperature_k * 9/5) - 459.67
        self.temperature_label.setText(f"{temperature_c:.0f}°C")

        weather_description = data["weather"][0]["description"]
        self.description_label.setText(weather_description)

        weather_id = data["weather"][0]["id"]
        self.emoji_label.setText(self.get_weather_emoji(weather_id))

    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
                return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""

if __name__ == '__main__':
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
