from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QScrollArea, QHBoxLayout
from PyQt6.QtCore import Qt
from .image import QtImage

class WeatherForecastCard(QFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.setFixedHeight(180)
        self.setStyleSheet("""
        background-color: rgba( 0, 0, 0, 50);
        border-radius: 10px;
        """)
        
        self.main_layout = QVBoxLayout(self)         
        self.main_layout.setContentsMargins(15 , 12, 15, 12)
        self.main_layout.setSpacing(10)
        self.setLayout(self.main_layout)
        
        self.today_label = QLabel("Хмарна погода до кінця дня")
        self.today_label.setFixedHeight(20)
        self.today_label.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
            background-color:  transparent;
        """)
        self.lineFrame = QFrame()
        self.lineFrame.setFrameShape(QFrame.Shape.HLine)

        self.lineFrame.setStyleSheet("""
            background-color: rgba( 255 , 255, 255, 100);
            max-height: 1px;
        """)
        
        self.main_layout.addWidget(self.today_label)
        self.main_layout.addWidget(self.lineFrame)
        
        self.scroll = QScrollArea()
        # Автоматичне підлаштовування скролу під розмір віджету
        self.scroll.setWidgetResizable(True)
        self.scroll.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.scroll.setStyleSheet("""
        background-color: transparent
        """)
        # self.main_layout.addWidget(self.scroll)

        forecast_data = [
            ("00:00", "01d.png", "-2°"),
            ("01:00", "01n.png", "5°"),
            ("02:00", "02d.png", "7°"),
            ("03:00", "02n.png", "1°"),
            ("04:00", "01d.png", "11°"),
            ("05:00", "01d.png", "15°"),
            ("06:00", "01d.png", "2°"),
            ("07:00", "01d.png", "9°"),
            ("08:00", "01d.png", "0°"),
            ("09:00", "01d.png", "4°"),
            ("10:00", "01d.png", "-3°"),
            ("11:00", "01d.png", "-1°"),
            ("12:00", "01d.png", "0°"),
            ("13:00", "01d.png", "1°"),
            ("14:00", "01d.png", "9°"),
            ("15:00", "01d.png", "7°"),
            ("16:00", "01d.png", "2°"),
            ("17:00", "01d.png", "19°"),
            ("18:00", "01d.png", "15°"),
            ("19:00", "01d.png", "13°"),
            ("20:00", "01d.png", "12°"),
            ("21:00", "01d.png", "1°"),
            ("22:00", "01d.png", "10°"),
            ("23:00", "01d.png", "11°"),
        ]

        self.forecast_content = QFrame()
        self.forecast_content.setStyleSheet("background-color: transparent;")
        self.forecast_layout = QHBoxLayout()
        self.forecast_content.setLayout(self.forecast_layout)
        self.forecast_layout.setSpacing(8)
        self.forecast_layout.setContentsMargins(0, 0, 0, 0)
        
        for time, img, temp in forecast_data:
            card = QFrame()
            card.setFixedWidth(75)
            card.setStyleSheet("background-color:transparent;")

            card_layout = QVBoxLayout(card)
            card_layout.setSpacing(7)
            card_layout.setContentsMargins(5, 8, 5, 8)
            
            time_label = QLabel(time)
            time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            time_label.setStyleSheet("""
                background-color:transparent;
                font-size:12px;
            """)
            
            picture_label = QtImage(
                f"assets/images/images_packs/classic/{img}", 35, 35, card
            )