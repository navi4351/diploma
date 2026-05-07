
import sys
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QHBoxLayout, QWidget, QVBoxLayout, QGridLayout
from PyQt6.QtGui import QColor, QPalette

# Создаем свой собственный виджет Color,yond который принимает единственный параметр цвета как str.
class Color(QWidget):
    def __init__(self, color):
        super().__init__()
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(color))
        self.setPalette(palette)

# Создаем главное окно приложения
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Моё приложение")
        layout = QGridLayout()
        # Создаём QHBoxLayout
                
        layout1 = QHBoxLayout()
        layout2 = QVBoxLayout()
        layout3 = QVBoxLayout()

        layout1.setContentsMargins(0,0,0,0)
        layout1.setSpacing(20)

        # Помещаем внутрь него красный блок
        layout1.addWidget(Color("green"))

        layout2.addWidget(Color("red"))
        layout2.addWidget(Color("purple"))
        layout2.addWidget(Color("yellow"))
        
        layout1.addLayout(layout2)
        
        layout1.addWidget(Color("purple"))
        
        layout3.addWidget(Color("red"))
        layout3.addWidget(Color("black"))

        layout1.addLayout(layout3)
        
        # Создаём основной виджет
        widget = QWidget()

        # Устанавливаем созданную компоновку
        widget.setLayout(layout1)

        # Делаем виджет главным в приложении
        self.setCentralWidget(widget)

# Создаем новое приложение
app = QApplication(sys.argv)

# Создаем новое окно
window = MainWindow()
window.show()

# Запуск приложения
app.exec()
