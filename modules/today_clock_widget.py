from PyQt6.QtWidgets import QFrame, QLabel, QHBoxLayout, QVBoxLayout

from PyQt6.QtCore import (
    Qt, 
    QTimer, #Таймер для виконання дій через інтервали часу
    QDateTime, #Отримує поточну дату та час
    QPointF, #Об'єкт який зберігає розташування точки на екрані
)

from PyQt6.QtGui import (
    QPainter, #Малювання графічних елементів
    QColor, #Робота з кольорами
    QPen, #Налаштування контура, стилей та товщини ліній
    QFont
)

import math

class Clock(QFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.setFixedSize(160, 160)
        self.setStyleSheet("background-color: transparent")
        
        self.timer = QTimer(self)
        # timeout - сигнал який відпрацьовує по закінченню часу
        self.timer.timeout.connect(self.update)
        # запускаємо таймер кожну секунду
        self.timer.start(1000)
    
    # Спеціальний метод який дозволяє малювати
    def paintEvent(self, event):
        painter = QPainter(self) #створюємо пензлик для малювання
        
        # Вмикаємо згладжування
        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )
        
        center_x = self.width() / 2
        center_y = self.height() / 2
        
        radius = 73
        
        # Вимикаємо контур фігури
        painter.setPen(Qt.PenStyle.NoPen)
        
        #Задаємо колір пензлика
        painter.setBrush(QColor(0, 0, 0, 30))
        
        # drawEllipse - малюємо коло чи овал
        # передаємо центральну точку кола та два радіуси по горизонталі та вертикалі
        painter.drawEllipse(
            QPointF(center_x, center_y),
            radius,
            radius
        )
        
        pen = QPen(
            QColor(255, 255, 255, 50),
            3, # Товщина лінії
            Qt.PenStyle.SolidLine, # Цільна лінія
            Qt.PenCapStyle.RoundCap # Закруглена лінія
        )
        
        # Встановлюємо налаштування для нашого пензлика
        painter.setPen(pen)
        
        for i in range(12):
            angle = math.radians(i * 30 - 90)
            
            x1 = center_x + math.cos(angle) * 55
            y1 = center_y + math.sin(angle) * 55
            
            x2 = center_x + math.cos(angle) * 65
            y2 = center_y + math.sin(angle) * 65
            
            # Малюємо лінію по двом точкам
            painter.drawLine(
                QPointF(x1, y1),
                QPointF(x2, y2)
            )
            
        # Отримуємо поточний час та перетворюємо його на рядок формата години:хвилини
        current_time = QDateTime.currentDateTime().toString("HH:mm")
        
        painter.setPen(QColor("white"))
        painter.setFont(QFont("Arial", 18))
        
        # Пишемо текст на екрані
        # rect() - отримуємо область всього віджету де ми можемо малювати
        painter.drawText(
            self.rect(),
            Qt.AlignmentFlag.AlignCenter,
            current_time
        )
        # Завершуємо процес малювання
        painter.end()

class ClockCard(QFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.setFixedSize(370,285)
        self.setStyleSheet("""
            background-color: rgba(0,0,0,50);
            border-radius: 10px;
        """)
        
        self.main_layout = QVBoxLayout(self)         
        self.main_layout.setContentsMargins(15 , 12, 15, 12)
        self.main_layout.setSpacing(10)
        self.setLayout(self.main_layout)
        
        self.clock = Clock(self)
        self.main_layout.addWidget(self.clock)