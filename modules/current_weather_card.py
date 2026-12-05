from PyQt6.QtWidgets import (
    QFrame,
    QLabel,
    QHBoxLayout,
    QVBoxLayout
)

from PyQt6.QtCore import Qt

from modules.image import QtImage


class CurrentWeatherCard(QFrame):
    def __init__(self, city_name, temp, weather, min_max, weather_icon, parent):
        super().__init__(parent)

        # ============================================================
        # 1. СОХРАНЕНИЕ ПОЛУЧЕННЫХ ДАННЫХ
        # ============================================================

        self.city_name = city_name
        self.temp = temp
        self.weather = weather
        self.min_max = min_max
        self.weather_icon = weather_icon

        # ============================================================
        # 2. НАСТРОЙКА ОСНОВНОЙ КАРТОЧКИ
        # ============================================================

        self.setFixedSize(370, 285)

        self.setStyleSheet("""
            background-color: rgba(0, 0, 0, 30);
            border-radius: 12px;
        """)

        # ============================================================
        # 3. СОЗДАНИЕ ГЛАВНОГО LAYOUT
        # ============================================================

        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(15, 12, 15, 12)
        self.main_layout.setSpacing(10)

        self.setLayout(self.main_layout)

        # ============================================================
        # 4. ВЕРХНЯЯ ЧАСТЬ КАРТОЧКИ
        # ============================================================

        # Создаём горизонтальный layout для иконки и названия позиции
        self.header_layout = QHBoxLayout()

        # Иконка текущего местоположения
        self.location_icon = QtImage(
            "assets/images/arrow.png",
            15,
            15,
            self
        )

        # Название текущей позиции
        self.header_label = QLabel("Поточна позиція")
        self.header_label.setStyleSheet("""
            font-size: 14px;
            font-weight: bold;
            background-color: transparent;
            color: white;
        """)

        # Добавляем элементы в layout
        self.header_layout.addWidget(self.location_icon)
        self.header_layout.addWidget(self.header_label)
        self.header_layout.addStretch()

        self.main_layout.addLayout(self.header_layout)

        # ============================================================
        # 5. РАЗДЕЛИТЕЛЬНАЯ ЛИНИЯ
        # ============================================================

        self.line = QFrame()
        self.line.setFrameShape(QFrame.Shape.HLine)

        self.line.setStyleSheet("""
            background-color: rgba(255, 255, 255, 100);
            border: none;
            max-height: 1px;
        """)

        self.main_layout.addWidget(self.line)

        # ============================================================
        # 6. НАЗВАНИЕ ГОРОДА
        # ============================================================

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

        # ============================================================
        # 7. ЦЕНТРАЛЬНАЯ ЧАСТЬ: ИКОНКА ПОГОДЫ И ТЕМПЕРАТУРА
        # ============================================================

        self.weather_layout = QHBoxLayout()
        self.weather_layout.setSpacing(10)

        self.weather_layout.addStretch()

        # Иконка текущей погоды
        self.icon_label = QtImage(
            self.weather_icon,
            80,
            80,
            self
        )

        # Текущая температура
        self.temp_label = QLabel(f"{self.temp}°")

        self.temp_label.setStyleSheet("""
            font-size: 64px;
            font-weight: bold;
            background-color: transparent;
            color: white;
        """)

        # Добавляем иконку и температуру
        self.weather_layout.addWidget(self.icon_label)
        self.weather_layout.addWidget(self.temp_label)
        self.weather_layout.addStretch()

        self.main_layout.addLayout(self.weather_layout)

        # ============================================================
        # 8. ОПИСАНИЕ ТЕКУЩЕЙ ПОГОДЫ
        # ============================================================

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

        # ============================================================
        # 9. МИНИМАЛЬНАЯ И МАКСИМАЛЬНАЯ ТЕМПЕРАТУРА
        # ============================================================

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