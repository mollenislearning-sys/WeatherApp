import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter the city name:", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel("", self)
        self.emoji_label = QLabel("", self)
        self.description_label = QLabel("", self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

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

        self.city_label.setObjectName('city_label')
        self.city_input.setObjectName('city_input')
        self.get_weather_button.setObjectName('get_weather_button')
        self.temperature_label.setObjectName('temperature_label')
        self.emoji_label.setObjectName('emoji_label')
        self.description_label.setObjectName('description_label')

        self.setStyleSheet("""
            QLabel, QPushButton, QLineEdit {
                font-family: Arial;
            }
            QLabel#city_label{
                font-size: 40px;
                font-style: italic;
            }
            QLineEdit#city_input{
                font-size: 40px;
                padding: 15px;
                min-width: 300px;
            }
            QPushButton#get_weather_button{
                font-size: 30px;
                font-weight: bold;
            }
            QLabel#temperature_label{
                font-size: 75px;
            }
            QLabel#emoji_label{
                font-size: 100px;
                font-family: Segoe UI emoji;
            }
            QLabel#description_label{
                font-size: 50px;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):

        api_key = "61b11ea591f9650577e9f1b8d950e7ca"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)
            else:
                self.display_error(data.get("message", "City not found."))

        except requests.exceptions.HTTPError:
            self.display_error("Error: Could not retrieve data. Check city name.")
        except requests.exceptions.RequestException:
            self.display_error("Error: Network connection problem.")

    def display_error(self, message):
        self.temperature_label.setText("Error")
        self.description_label.setText(message)
        self.emoji_label.setText("⚠️")

    def display_weather(self, data):
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"].title()
        weather_id = data["weather"][0]["id"]

        emoji = self.get_emoji(weather_id)

        self.temperature_label.setText(f"{temp:.1f}°C")
        self.description_label.setText(description)
        self.emoji_label.setText(emoji)
        self.setWindowTitle(f"Weather in {data['name']}")

    def get_emoji(self, weather_id):
        # Simplified logic based on OpenWeatherMap IDs
        if 200 <= weather_id < 300: # Thunderstorm
            return "⛈️"
        elif 300 <= weather_id < 600: # Drizzle/Rain
            return "🌧️"
        elif 600 <= weather_id < 700: # Snow
            return "❄️"
        elif 700 <= weather_id < 800: # Atmosphere (Mist, Smoke, etc.)
            return "🌫️"
        elif weather_id == 800: # Clear
            return "☀️"
        elif 801 <= weather_id < 900: # Clouds
            return "☁️"
        return "❓"


if __name__ == '__main__':
    app = QApplication(sys.argv)
    weatherApp = WeatherApp()
    weatherApp.show()
    sys.exit(app.exec_())