from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt
from modules.image import QtImage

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
        
        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(15, 12, 15, 12)
        self.main_layout.setSpacing(10)
        self.setLayout(self.main_layout)

        self.header_layout = QHBoxLayout()
        self.location_icon = QtImage(
            "assets/images/arrow.png",
            15,
            15,
            self
        )
        self.header_label = QLabel("Поточна позиція")
        self.header_label.setFixedHeight(20)
        self.header_label.setStyleSheet("""
            font-size: 15px;
            font-weight: bold;
            background-color: transparent;
            color: white;
        """)

        self.header_layout.addWidget(self.location_icon)
        self.header_layout.addWidget(self.header_label)
        self.header_layout.addStretch()
        self.main_layout.addLayout(self.header_layout)

        self.line = QFrame()
        self.line.setFrameShape(QFrame.Shape.HLine)

        self.line.setStyleSheet("""
            background-color: rgba(255, 255, 255, 100);
            border: none;
            max-height: 1px;
        """)

        self.main_layout.addWidget(self.line)

        self.city_label = QLabel(self.city_name)

        self.city_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.city_label.setStyleSheet("""
            font-size: 36px;
            font-weight: bold;
            background-color: transparent;
            color: white;
        """)

        self.main_layout.addWidget(self.city_label)

        self.weather_layout = QHBoxLayout()
        self.weather_layout.setSpacing(10)

        self.weather_layout.addStretch()

        # Иконка текущей погоды
        self.icon_label = QtImage(
            "assets/images/images_packs/classic/03d.png",
            80,
            80,
            self
        )

        # Текущая температура
        self.temp_label = QLabel(f"{self.temperature}°")

        self.temp_label.setStyleSheet("""
            font-size: 64px;
            font-weight: bold;
            background-color: transparent;
            color: white;
        """)

        self.weather_layout.addWidget(self.icon_label)
        self.weather_layout.addWidget(self.temp_label)
        self.weather_layout.addStretch()

        self.main_layout.addLayout(self.weather_layout)

        self.weather_label = QLabel(self.weather)

        self.weather_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.weather_label.setStyleSheet("""
            font-size: 20px;
            background-color: transparent;
            color: white;
        """)

        self.main_layout.addWidget(self.weather_label)

        self.min_max_label = QLabel(self.min_max)

        self.min_max_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.min_max_label.setStyleSheet("""
            font-size: 14px;
            background-color: transparent;
            color: white;
        """)

        self.main_layout.addWidget(self.min_max_label)
    def display_weather_data(self, data: dict):
        # `data` — словарь (dict) с ответом API. 
        # Метод .get("ключ") безопасно достаёт значение по имени ключа
        # и возвращает None, если ключа нет (вместо падения с KeyError). 
        # В кавычках — точные имена ключей из ответа API.
        city = data.get("name")  # Берём значение по ключу "name" из словаря `data`

        # data["weather"] — список (list); [0] берёт первый словарь в списке, 
        # а .get("main") достаёт из него значение по ключу "main"
        condition = data["weather"][0].get("main")

        # data["main"] — вложенный словарь с данными о погоде; через .get(...)
        # берём значения по ключам "temp", "temp_max" и "temp_min"
        temp = data["main"].get("temp")
        temp_max = data["main"].get("temp_max")
        temp_min = data["main"].get("temp_min")

        # Округляем полученные числа до целых
        temp = round(temp)
        temp_max = round(temp_max)
        temp_min = round(temp_min)

        # Записываем значения в текстовые поля интерфейса (str() переводит в строку, f"..." подставляет переменные в текст)
        self.city_label.setText(str(city))
        self.temp_label.setText(f"{temp}°")
        self.weather_label.setText(str(condition))
        self.min_max_label.setText(
        f"min.: {temp_min}° max.: {temp_max}°"
)