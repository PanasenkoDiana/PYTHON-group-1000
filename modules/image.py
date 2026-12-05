from PyQt6.QtWidgets import QLabel
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt

from PIL import Image
from PIL.ImageQt import ImageQt

class QtImage(QLabel):
    def __init__(self, image_path, width, height, parent):
        QLabel.__init__(self, parent)
        self.image_path = image_path
        self.width = width
        self.height = height

        self.setFixedSize(self.width, self.height)

        self.setStyleSheet("""
            background-color: transparent;
            border: none;
        """)

        image = Image.open(self.image_path)

        qt_image = ImageQt(image)

        pixmap = QPixmap(QImage(qt_image))

        pixmap = pixmap.scaled(
            self.width,
            self.height,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self.setPixmap(pixmap)