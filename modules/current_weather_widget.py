from PyQt6.QtWidgets import QFrame

class CurrentWeatherCard(QFrame):
    def __init__(self,city_name,temperature,weather,min_max,parent):
        super().__init__(parent)
        self.city_name = city_name
        self.temperature = temperature
        self.weather = weather
        self.min_max = min_max
        self.setFixedSize(370,285)
        # rgba(0,0,0, 1) - задає колір та його прозорість (прозорість можна задати від 0 до 255)
        # alpha
        self.setStyleSheet("""
            background-color: rgba(0,0,0,50);
            border-radius: 10px;
            """)
        
