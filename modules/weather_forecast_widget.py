
from PyQt6.QtWidgets import (
    QFrame,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
    QScrollArea,
    QPushButton
)
from PyQt6.QtCore import Qt

from .image import QtImage


class WeatherForecastWidget(QFrame):
    def __init__(self):
        super().__init__()

        self.setFixedHeight(180)

        self.setStyleSheet("""
            background-color: rgba(0, 0, 0, 50);
            border-radius: 10px;
            color: white;
        """)

        self.left_button = QPushButton("‹")
        self.left_button.setFixedSize(25, 40)
        self.left_button.setStyleSheet("""
            background: transparent;
            border: none;
            color: white;
            font-size: 24px;
        """)

        self.right_button = QPushButton("›")
        self.right_button.setFixedSize(25, 40)
        self.right_button.setStyleSheet("""
            background: transparent;
            border: none;
            color: white;
            font-size: 24px;
        """)

        self.left_button.clicked.connect(self.scroll_left)
        self.right_button.clicked.connect(self.scroll_right)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 12, 15, 12)
        main_layout.setSpacing(10)

        title = QLabel("Хмарна погода до кінця дня")
        title.setFixedHeight(20)
        title.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            background: transparent;
        """)

        self.lineFrame = QFrame()
        self.lineFrame.setFrameShape(QFrame.Shape.HLine)
        self.lineFrame.setStyleSheet("""
            background-color: rgba(255, 255, 255, 100);
            max-height: 1px;
        """)

        main_layout.addWidget(title)
        main_layout.addWidget(self.lineFrame)

        # Статические данные прогноза
        forecast_data = [
            ("12:00", "01d.png", "21°"),
            ("15:00", "02d.png", "23°"),
            ("18:00", "03d.png", "20°"),
            ("21:00", "01n.png", "17°"),
            ("00:00", "01n.png", "15°"),
            ("03:00", "04n.png", "14°"),
            ("06:00", "02d.png", "13°"),
            ("09:00", "01d.png", "17°"),

            ("12:00", "02d.png", "22°"),
            ("15:00", "03d.png", "24°"),
            ("18:00", "04d.png", "19°"),
            ("21:00", "01n.png", "16°"),
            ("00:00", "02n.png", "14°"),
            ("03:00", "04n.png", "12°"),
            ("06:00", "03d.png", "13°"),
            ("09:00", "01d.png", "18°"),

            ("12:00", "01d.png", "22°"),
            ("15:00", "02d.png", "25°"),
            ("18:00", "03d.png", "21°"),
            ("21:00", "01n.png", "18°"),
        ]

        # Область горизонтальной прокрутки
        self.forecast_scroll = QScrollArea()
        
        # Автоподгон размера виджета внутри скролла
        # область прокрутки сама меняет размер виджета внутри себя, 
        # чтобы он влезал в окно и не оставалось пустого места или обрезанных краёв.
        self.forecast_scroll.setWidgetResizable(True)

        self.forecast_scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.forecast_scroll.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.forecast_scroll.setStyleSheet("""
                background: transparent;
                border: none;
        """)

        # Контейнер карточек
        self.forecast_content = QFrame()
        self.forecast_content.setStyleSheet("""
            background: transparent;
        """)

        forecast_layout = QHBoxLayout(self.forecast_content)
        forecast_layout.setSpacing(8)
        forecast_layout.setContentsMargins(0, 0, 0, 0)

        # Создание карточек прогноза
        for time, icon, temperature in forecast_data:
            card = QFrame()
            card.setFixedWidth(75)
            card.setStyleSheet("""
                background-color: transparent;
                border-radius: 8px;
            """)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(5, 8, 5, 8)
            card_layout.setSpacing(7)

            time_label = QLabel(time)
            time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            time_label.setStyleSheet("""
                font-size: 12px;
                background-color: transparent;
            """)

            icon_label = QtImage(
                f"assets/images/images_packs/classic/{icon}",
                35,
                35,
                card
            )

            temperature_label = QLabel(temperature)
            temperature_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            temperature_label.setStyleSheet("""
                font-size: 16px;
                font-weight: bold;
                background-color: transparent;
            """)

            card_layout.addWidget(time_label)
            card_layout.addWidget(
                icon_label,
                alignment=Qt.AlignmentFlag.AlignCenter
            )
            card_layout.addWidget(temperature_label)

            forecast_layout.addWidget(card)

        # Подключаем контейнер карточек к прокрутке
        self.forecast_scroll.setWidget(self.forecast_content)

        # Контейнер для стрелок и области прокрутки
        self.scroll_layout = QHBoxLayout()
        self.scroll_layout.setContentsMargins(0, 0, 0, 0)
        self.scroll_layout.setSpacing(5)

        self.scroll_layout.addWidget(self.left_button)
        self.scroll_layout.addWidget(self.forecast_scroll)
        self.scroll_layout.addWidget(self.right_button)
        main_layout.addLayout(self.scroll_layout)

    def scroll_left(self):
        scroll_bar = self.forecast_scroll.horizontalScrollBar()
        scroll_bar.setValue(scroll_bar.value() - 150)


    def scroll_right(self):
        scroll_bar = self.forecast_scroll.horizontalScrollBar()
        scroll_bar.setValue(scroll_bar.value() + 150)