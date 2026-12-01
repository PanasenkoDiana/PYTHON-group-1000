from PyQt6.QtWidgets import QFrame, QLabel, QHBoxLayout, QVBoxLayout
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt

class WeatherWidget(QFrame):
    def __init__(self, temp, weather, city_name, parent, min_max, background_color, time, image):
        QFrame.__init__(self, parent)
        self.temp = temp
        self.weather = weather
        self.city_name = city_name
        self.min_max = min_max
        self.background_color = background_color
        self.time = time
        self.image = image
        
        self.setStyleSheet(f"background-color:{self.background_color}")
        self.setFixedSize(350, 100)
        
        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(10, 5, 10, 5)
        self.main_layout.setSpacing(2)
        self.setLayout(self.main_layout)

        self.top_layout = QHBoxLayout()
        self.top_layout.setSpacing(10)

        self.bottom_layout = QHBoxLayout()
        self.bottom_layout.setSpacing(10)

        self.temp_label = QLabel(self.temp)
        # font-weight: bold; - встановлюємо жирний шрифт
        # background-color: transparent; - встановлюємо прозорий фон
        self.temp_label.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
            background-color: transparent;
        """)

        self.city_label = QLabel(self.city_name)
        self.city_label.setStyleSheet("""
            color: white;
            font-size: 18px;
            font-weight: bold;
            background-color: transparent;
        """)
        self.time_label = QLabel(self.time)
        self.time_label.setStyleSheet("""
            color: white;
            font-size: 12px;
            background-color: transparent;
        """)

        self.weather_label = QLabel(self.weather)
        self.weather_label.setStyleSheet("""
            color: white;
            font-size: 12px;
            background-color: transparent;
        """)

        self.min_max_label = QLabel(self.min_max)
        self.min_max_label.setStyleSheet("""
            color: white;
            font-size: 12px;
            background-color: transparent;
        """)

        image = Image.open(self.image)
        qt_image = ImageQt(image)
        pixmap = QPixmap(QImage(qt_image)).scaled(15,15,Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.label_image = QLabel(self)
        self.label_image.setFixedSize(15,15)
        self.label_image.setPixmap(pixmap)
        
        
        # addStretch - метод який розтягує порожню область 
        self.top_layout.addWidget(self.label_image)
        self.top_layout.addWidget(self.city_label)
        self.top_layout.addStretch()
        self.top_layout.addWidget(self.temp_label)
        
        self.bottom_layout.addWidget(self.weather_label)
        self.bottom_layout.addStretch()
        self.bottom_layout.addWidget(self.min_max_label)

        self.main_layout.addLayout(self.top_layout)
        self.main_layout.addWidget(self.time_label)
        self.main_layout.addLayout(self.bottom_layout)