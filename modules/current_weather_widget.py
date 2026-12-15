from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel
from .image import QtImage 
from PyQt6.QtCore import Qt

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
        
        self.main_layout = QVBoxLayout(self)         
        self.main_layout.setContentsMargins(15 , 12, 15, 12)
        self.main_layout.setSpacing(10)
        self.setLayout(self.main_layout)
        
        self.top_layout = QHBoxLayout( )
        self.arrow_label = QtImage("assets/images/arrow.png", 15, 15, self )
        # назва об'єкту = клас за яким створюється об'єкт
        # назва об'єкту це теж саме що і назва змінної
        self.text = QLabel("Поточна позиція")
        # setFixedHeight - метод для встановлення лише висоти
        self.text.setFixedHeight(20)
        self.text.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
            background-color:  transparent;
        """)
        self.top_layout.addWidget(self.arrow_label)
        self.top_layout.addWidget(self.text)
        self.top_layout.addStretch()
        self.main_layout.addLayout(self.top_layout)
        
        self.line_frame = QFrame()
        # setFrameShape - метод який задає форму для фрейму
        # QFrame.Shape.HLine - звичайна горизонтальна лінія
        self.line_frame.setFrameShape(QFrame.Shape.HLine)
        self.line_frame.setStyleSheet("""
            background-color: rgba( 255 , 255, 255, 100);
            max-height: 1px;
        """)
        self.main_layout.addWidget(self.line_frame)
        
        self.center_layout = QHBoxLayout()
        
        self.city_label = QLabel(self.city_name)
        self.city_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.city_label.setStyleSheet("""
            color: white;
            font-size: 36px;
            font-weight: bold;
            background-color:  transparent;
        """)
        self.main_layout.addWidget(self.city_label)
        self.weather_item = QtImage("assets/images/images_packs/classic/03d.png", 80, 80, self)
        self.temp_label = QLabel(self.temperature)
        self.temp_label.setStyleSheet("""
            color: white;
            font-size: 64px;
            font-weight: bold;
            background-color:  transparent;
        """)
        self.center_layout.addStretch()
        self.center_layout.addWidget(self.weather_item)
        self.center_layout.addWidget(self.temp_label)
        self.center_layout.addStretch()
        self.main_layout.addLayout(self.center_layout)
        
        self.weather_text = QLabel(self.weather)
        self.weather_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.weather_text.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
            background-color:  transparent;
        """)
        
        self.main_layout.addWidget(self.weather_text)
        self.min_max_text = QLabel(self.min_max)
        self.min_max_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.min_max_text.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
            background-color:  transparent;
        """)
        self.main_layout.addWidget(self.min_max_text)
        
    def display_weather_data(self, data: dict):
        # метод get - метод словників який дозволяє безпечно
        # отримувати данні за назвою ключа.
        # Якщо ключа не існює (None), то программа не завершить роботу
        city = data.get("name")
        weather = data["weather"][0].get("main")
        temp = data["main"].get("temp")
        temp_max = data["main"].get("temp_max")
        temp_min = data["main"].get("temp_min")

        # ф-ція round - дозволяє округлити до найближчого цілого числа
        temp = round(temp)
        temp_max = round(temp_max)
        temp_min = round(temp_min)

        # Метод setText - метод який дозволяє встановити значення у текстове поле
        self.city_label.setText(str(city))
        self.temp_label.setText(f'{temp}°')
        self.weather_text.setText(str(weather))
        self.min_max_text.setText(f"min: {temp_min}° max: {temp_max}°")