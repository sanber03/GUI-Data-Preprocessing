from PySide6.QtCore import Qt
from ui_design_1 import Ui_MainWindow
from PySide6.QtWidgets import QApplication,QMainWindow,QPushButton, QWidget
import sys
from design import MySideBar


app=QApplication(sys.argv)

window=MySideBar()

window.show()
app.exec()