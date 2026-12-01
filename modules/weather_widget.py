from PyQt6.QtWidgets import QFrame, QLabel, QHBoxLayout, QVBoxLayout

class WeatherWidget(QFrame):
    def __init__(self, temp, weather, city_name, parent, min_max, background_color):
        QFrame.__init__(self, parent)
        self.temp = temp
        self.weather = weather
        self.city_name = city_name
        self.min_max = min_max
        self.background_color = background_color
        
        self.setStyleSheet(f"background-color:{self.background_color}")
        self.setFixedSize(300, 100)
