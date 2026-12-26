
from PyQt6.QtWidgets import (
    QFrame,
    QLabel,
    QHBoxLayout,
    QVBoxLayout
)
from PyQt6.QtCore import Qt

from .image import QtImage


class WeatherChartWidget(QFrame):
    def __init__(self):
        super().__init__()

        self.setFixedHeight(250)

        self.setStyleSheet("""
            background-color: rgba(0, 0, 0, 50);
            border-radius: 10px;
            color: white;
        """)

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 12, 15, 12)
        self.main_layout.setSpacing(8)

        self.title = QLabel("Прогноз на 12 годин")
        self.title.setFixedHeight(20)
        self.title.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            background: transparent;
        """)

        self.line = QFrame()
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setStyleSheet("""
            background-color: rgba(255, 255, 255, 100);
            max-height: 1px;
        """)

        self.main_layout.addWidget(self.title)
        self.main_layout.addWidget(self.line)

        # Статические данные прогноза
        forecast_data = [
            ("01d.png", 5),
            ("01d.png", 7),
            ("02d.png", 10),
            ("01d.png", 15),
            ("03d.png", 20),
            ("01d.png", 18),
            ("02d.png", 14),
            ("03d.png", 12),
            ("01d.png", 10),
            ("02d.png", 8),
            ("03d.png", 6),
            ("01d.png", 4),
        ]

        # Контейнер иконок
        self.icons_layout = QHBoxLayout()
        self.icons_layout.setSpacing(5)
        self.icons_layout.setContentsMargins(0, 0, 40, 0)

        for icon, temperature in forecast_data:
            icon_label = QtImage(
                f"assets/images/images_packs/classic/{icon}",
                25,
                25,
                self
            )

            self.icons_layout.addWidget(
                icon_label,
                stretch=1,
                alignment=Qt.AlignmentFlag.AlignCenter
            )

        self.main_layout.addLayout(self.icons_layout)

        # Контейнер графика
        self.chart_layout = QHBoxLayout()
        self.chart_layout.setSpacing(5)

        # Область со столбцами
        self.bars_layout = QHBoxLayout()
        self.bars_layout.setSpacing(5)
        self.bars_layout.setContentsMargins(0, 0, 0, 0)

        for icon, temperature in forecast_data:
            bar = QFrame()
            bar.setFixedSize(18, temperature * 4)

            bar.setStyleSheet("""
                background-color: #f5d34e;
                border: none;
                border-radius: 2px;
            """)

            # Контейнер столбика без фона
            bar_container = QFrame()
            bar_container.setStyleSheet("""
                background: transparent;
                border: none;
            """)

            bar_container.setMinimumWidth(0)

            bar_container_layout = QVBoxLayout(bar_container)
            bar_container_layout.setContentsMargins(0, 0, 0, 0)
            bar_container_layout.addStretch()
            bar_container_layout.addWidget(
                bar,
                alignment=Qt.AlignmentFlag.AlignCenter
            )

            self.bars_layout.addWidget(bar_container, stretch=1)

        self.chart_layout.addLayout(self.bars_layout, stretch=1)

        # Температурная шкала
        self.temperature_layout = QVBoxLayout()
        self.temperature_layout.setSpacing(0)

        for temperature in [
            "25°", "20°", "15°", "10°",
            "5°", "0°", "-5°", "-10°"
        ]:
            label = QLabel(temperature)
            label.setFixedWidth(35)

            label.setStyleSheet("""
                font-size: 12px;
                background: transparent;
            """)

            self.temperature_layout.addWidget(label)

        self.chart_layout.addLayout(self.temperature_layout)

        self.main_layout.addLayout(self.chart_layout)
