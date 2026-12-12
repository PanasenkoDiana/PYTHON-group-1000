from PyQt6.QtWidgets import (
    QMainWindow,
    QFrame,
    QHBoxLayout,
    QVBoxLayout,
    QScrollArea
)

from .current_weather_widget import CurrentWeatherCard

from PyQt6.QtGui import QMouseEvent
from PyQt6.QtCore import Qt
from .weather_widget import WeatherWidget
from .today_clock_widget import TodayClockCard
from .button import *

from modules.app import app

import json
import os


class MainWindow(QMainWindow):
    def __init__(self, width, height, x, y, background, title):
        super().__init__()

        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.title = title
        self.background_color = background

        self.setStyleSheet(
            f"background-color: {self.background_color};"
        )

        self.setWindowTitle(self.title)
        self.setGeometry(self.x, self.y, self.width, self.height)

        self.frame = QFrame(parent=self)
        self.setCentralWidget(self.frame)

        self.layout = QHBoxLayout()
        self.layout.setSpacing(0)
        self.layout.setContentsMargins(0, 0, 0, 0)

        self.frame.setLayout(self.layout)

        # ЛЕВАЯ ЧАСТЬ: SCROLL AREA

        self.scroll_area = QScrollArea(parent=self.frame)
        self.scroll_area.setFixedWidth(370)
        self.scroll_area.setWidgetResizable(False)

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.scroll_area.setStyleSheet(
            "background-color: #3b4252;"
        )

        self.scroll_content = QFrame(parent=self.scroll_area)
        self.scroll_content.setFixedWidth(370)

        self.scroll_content.setStyleSheet(
            "background-color: #434c5e;"
        )

        self.scroll_layout = QVBoxLayout()
        self.scroll_layout.setSpacing(15)
        self.scroll_layout.setContentsMargins(10, 10, 10, 10)

        self.scroll_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.scroll_content.setLayout(self.scroll_layout)

        self.scroll_area.setWidget(self.scroll_content)

        self.layout.addWidget(self.scroll_area)

        # СОЗДАНИЕ СТАТИЧЕСКИХ КАРТОЧЕК

        self.weather = WeatherWidget("0°", "snow", "Dnipro", self, "min-0°, max-3°", "red", "20:29")

        self.scroll_layout.addWidget(self.weather)

        self.scroll_content.setFixedHeight(
            self.height
        )
        # ПРАВАЯ ЧАСТЬ: ГЛАВНОЕ ОКНО

        self.right_frame = QFrame(parent=self.frame)

        self.right_frame.setStyleSheet(
            "background-color: #d08770;"
        )

        self.right_layout = QHBoxLayout()
        self.right_frame.setLayout(self.right_layout)

        self.layout.addWidget(self.right_frame)

        # ТВОЯ КНОПКА

        # self.button = Button(
        #     "Click me",
        #     self.right_frame,
        #     100,
        #     50,
        #     "green",
        #     "black"
        # )

        # self.right_layout.addWidget(self.button)

        # self.button.clicked.connect(self.mouseClick)
        # self.current_weather = CurrentWeatherCard(
        #     "Dnipro",
        #     "-12°",
        #     "snow",
        #     "min-0°, max-12°",
        #     parent=self.right_frame
        # )
        self.current_weather = CurrentWeatherCard(
            city_name="Загрузка...",
            temperature="--",
            weather="Загрузка...",
            min_max="Мин.: -- Макс.: --",
            parent=self
        )

        self.right_layout.addWidget(self.current_weather)
        self.get_weather_data()
        self.today_clock = TodayClockCard(parent = self)
        self.right_layout.addWidget(self.today_clock)

    def get_weather_data(self):
        # Получаем путь к текущему файлу (__file__), 
        # поднимаемся на два уровня вверх
        # (папка текущего файла -> папка родителя -> корень проекта)
        project_dir = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        # Собираем полный путь к файлу test.json внутри папки проекта
        file_path = os.path.join(
            project_dir,
            "test.json"
        )
    
        # `open(...)` просит компьютер открыть файл по адресу `file_path`.
        # `"r"` (от англ. read — читать) значит: 
        # «мы будем только читать файл, ничего не меняя».
        # `encoding="utf-8"` — это «алфавит» (кодировка), 
        # чтобы правильно читались русские/украинские буквы и значки (например, `°`).
        # `with ... as file:` — умная «коробка» для работы с файлом: 
        # мы называем открытый файл `file`, а когда выйдем из этого блока, 
        # Python сам закроет файл, чтобы не занять его зря.
        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:
            # Преобразуем JSON из файла в словарь/структуру Python (тот самый `data`)
            data = json.load(file)

        # Передаём загруженные данные в виджет/объект текущей погоды для отрисовки на экране
        self.current_weather.display_weather_data(data)

    def mouseClick(self):

        print("Button clicked")

    def mousePressEvent(self, event: QMouseEvent):

        if event.button() == Qt.MouseButton.RightButton:
            print("right mouse button")

        elif event.button() == Qt.MouseButton.LeftButton:
            print("more lefter mouse button")

        return super().mousePressEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent):

        if event.button() == Qt.MouseButton.RightButton:
            print("right mouse button2")

        elif event.button() == Qt.MouseButton.LeftButton:
            print("more lefter mouse button2")

        return super().mouseReleaseEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent):

        print(event.pos())

        return super().mouseMoveEvent(event)


main_window = MainWindow(1200, 800, 0, 0, "grey", "Weather app")