from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QVBoxLayout
)

from PyQt6.QtCore import (
    Qt,        # Настройки и константы интерфейса
    QTimer,    # Таймер для выполнения действий через интервалы времени
    QDateTime, # Получение текущей даты и времени
    QPointF    # Объект, который хранит положение точки на экране.
               # F означает, что координаты могут быть дробными
)

from PyQt6.QtGui import (
    QPainter, # Рисование графических элементов
    QColor,   # Работа с цветами
    QPen,     # Настройка контура, толщины и стиля линий
    QFont     # Настройка шрифта и размера текста
)

import math  # Математические функции: синус, косинус, корень, число π и другие

class Clock(QFrame):
    def __init__(self, parent):
        super().__init__(parent)

        # setFixedSize() — устанавливает фиксированный размер часов
        self.setFixedSize(160, 160)
        self.setStyleSheet("background-color: transparent")

        # QTimer() — создаёт таймер, который позволяет выполнять действия через определённое время
        self.timer = QTimer(self)

        # timeout — сигнал, который срабатывает по окончании заданного времени
        # connect() — подключает к сигналу действие, которое нужно выполнить
        # update() — сообщает PyQt6, что часы нужно перерисовать
        self.timer.timeout.connect(self.update)

        # start() — запускает таймер
        # 1000 миллисекунд = 1 секунда
        self.timer.start(1000)

    # paintEvent() — специальный метод PyQt6, который вызывается,
    # когда необходимо нарисовать или обновить изображение часов
    def paintEvent(self, event):

        # QPainter() — создаёт инструмент для рисования на нашем виджете
        painter = QPainter(self)

        # setRenderHint() — включает сглаживание,
        # чтобы линии и круги выглядели ровными, без острых краёв
        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # width() — получает ширину часов. !Это не свойство - это метод
        # height() — получает высоту часов
        # Делим значения пополам, чтобы найти центр часов
        center_x = self.width() / 2
        center_y = self.height() / 2

        # Устанавливаем радиус циферблата
        radius = 73

        # setPen() — задаёт настройки контура фигур
        # NoPen — отключает обводку фигуры
        painter.setPen(Qt.PenStyle.NoPen)

        # setBrush() — выбирает цвет заливки фигуры
        # QColor() — создаёт цвет по значениям красного, зелёного и синего
        # Последнее число отвечает за прозрачность цвета
        painter.setBrush(QColor(0, 0, 0, 30))

        # drawEllipse() — рисует круг или овал
        # Первые два значения — координаты центра круга
        # Последние два — радиус по горизонтали и вертикали
        painter.drawEllipse(
            QPointF(center_x, center_y),
            radius,
            radius
        )

        # QPen() — создаёт настройки для рисования линий
        pen = QPen(
            QColor(255, 255, 255, 50),  # Цвет делений
            3,                           # Толщина линий
            Qt.PenStyle.SolidLine,       # Сплошная линия
            Qt.PenCapStyle.RoundCap      # Закруглённые концы линий
        )

        # Устанавливаем созданные настройки для рисования
        painter.setPen(pen)

        # Создаём 12 делений на циферблате
        for i in range(12):

            # radians() — переводит градусы в специальный формат,
            # который необходим для математических вычислений
            # Каждое следующее деление поворачивается на 30 градусов
            angle = math.radians(i * 30 - 90)

            # cos() и sin() — математические функции,
            # которые помогают определить положение точки на круге
            # Получаем координаты начала деления относительно центра часов
            x1 = center_x + math.cos(angle) * 55
            y1 = center_y + math.sin(angle) * 55

            # Получаем координаты конца деления
            # Разница между координатами начала и конца создаёт длину линии
            x2 = center_x + math.cos(angle) * 65
            y2 = center_y + math.sin(angle) * 65

            # QPointF() — создаёт точку по координатам X и Y
            # drawLine() — рисует линию между двумя указанными точками
            painter.drawLine(
                QPointF(x1, y1),
                QPointF(x2, y2)
            )

        # currentDateTime() — получает текущую дату и время
        # toString() — преобразует время в текстовый формат
        # HH — часы, mm — минуты
        current_time = QDateTime.currentDateTime().toString("HH:mm")

        # setPen() — устанавливает белый цвет для отображения текста
        painter.setPen(QColor("white"))

        # QFont() — создаёт настройки шрифта
        # Arial — название шрифта, 18 — размер текста
        painter.setFont(
            QFont("Arial", 18)
        )

        # rect() — получает область всего виджета, в которой можно рисовать
        # AlignCenter — размещает текст по центру этой области
        # drawText() — отображает текст на экране
        painter.drawText(
            self.rect(),
            Qt.AlignmentFlag.AlignCenter,
            current_time
        )

        # end() — завершает процесс рисования
        painter.end()


class TodayClockCard(QFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.setFixedSize(370, 285)

        self.setStyleSheet("""
            background-color: rgba(0, 0, 0, 50);
            border-radius: 10px;
        """)

        self.main_layout = QVBoxLayout()

        self.main_layout.setContentsMargins(15, 12, 15, 12)

        self.main_layout.setSpacing(10)

        self.setLayout(self.main_layout)

        self.header_label = QLabel("Сьогодні")
        self.header_label.setFixedHeight(20)
        self.header_label.setStyleSheet("""
            font-size: 15px;
            font-weight: bold;
            background-color: transparent;
            color: white;
        """)
        # Создаём горизонтальный слой для заголовка
        self.header_layout = QHBoxLayout()

        # Добавляем заголовок
        self.header_layout.addWidget(self.header_label)

        # Добавляем свободное пространство справа
        self.header_layout.addStretch()

        # Добавляем заголовочный слой в основной
        self.main_layout.addLayout(self.header_layout)

        self.line = QFrame()

        self.line.setFrameShape(QFrame.Shape.HLine)

        self.line.setStyleSheet("""
            background-color: rgba(255, 255, 255, 100);
            border: none;
            max-height: 1px;
        """)

        self.main_layout.addWidget(self.line)

        self.date_layout = QHBoxLayout()

        self.weekday_label = QLabel()

        self.date_label = QLabel()

        self.weekday_label.setStyleSheet("""
            font-size: 20px;
            background-color: transparent;
            color: white;
        """)

        self.date_label.setStyleSheet("""
            font-size: 20px;
            background-color: transparent;
            color: white;
        """)

        self.date_layout.addWidget(self.weekday_label)
        self.date_layout.addStretch()
        self.date_layout.addWidget(self.date_label)

        self.main_layout.addLayout(self.date_layout)

        # Создаём объект часов и передаём ему родительскую карточку
        self.clock = Clock(self)

        # Добавляем часы в основной слой
        # AlignCenter — выравнивание по центру
        self.main_layout.addWidget(
            self.clock,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Создаём таймер для автоматического обновления даты
        self.date_timer = QTimer(self)

        # Подключаем сигнал таймера к методу update_date
        # Метод будет вызываться при каждом срабатывании таймера
        self.date_timer.timeout.connect(self.update_date)

        # Устанавливаем интервал обновления — 60000 миллисекунд (1 минута)
        self.date_timer.start(60000)

        # Вызываем метод сразу после создания карточки,
        # чтобы дата и день недели появились без ожидания таймера
        self.update_date()

    # Метод для получения и отображения текущей даты
    def update_date(self):

        # Получаем текущую дату и время компьютера
        current_date = QDateTime.currentDateTime()

        # Создаём список дней недели
        # Порядок соответствует нумерации Qt: от 1 (понедельник) до 7 (воскресенье)
        weekdays = [
            "Понеділок",
            "Вівторок",
            "Середа",
            "Четвер",
            "П'ятниця",
            "Субота",
            "Неділя"
        ]

        # Получаем номер текущего дня недели
        # dayOfWeek() возвращает число от 1 до 7
        # Вычитаем 1, потому что индексы списка начинаются с 0
        weekday = weekdays[
            current_date.date().dayOfWeek() - 1
        ]

        # Преобразуем текущую дату в строку формата день.месяц.год
        # Например: 12.12.2026
        date = current_date.toString("dd.MM.yyyy")

        # Устанавливаем полученный день недели в текстовое поле
        self.weekday_label.setText(weekday)

        # Устанавливаем полученную дату в текстовое поле
        self.date_label.setText(date)
