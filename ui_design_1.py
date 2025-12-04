# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'design.ui'
##
## Created by: Qt User Interface Compiler version 6.7.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QStackedWidget,
    QTabWidget, QTableWidget, QTableWidgetItem, QTextEdit,
    QVBoxLayout, QWidget)
import Resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(622, 353)
        MainWindow.setStyleSheet(u"background-color: rgb(245, 250, 254);")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.Icon_Name_Widget = QWidget(self.centralwidget)
        self.Icon_Name_Widget.setObjectName(u"Icon_Name_Widget")
        self.Icon_Name_Widget.setStyleSheet(u"QWidget{\n"
"	background-color: rgb(31, 149, 239);\n"
"    color : White;\n"
"}\n"
"QPushButton{\n"
" color :white;\n"
" text-align:left;\n"
" height: 15px;\n"
" border : none;\n"
" padding-left:10px;\n"
" border-top-left-radius:10px;\n"
" border-bottom-left-right:10px;\n"
"}\n"
"QPushButton:Checked{\n"
" background-color:#F5FAFE;\n"
" color:#1F95EF;\n"
" font-weight:bold;\n"
"}")
        self.verticalLayout_4 = QVBoxLayout(self.Icon_Name_Widget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, -1, 0, -1)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(-1, -1, 20, -1)
        self.label_2 = QLabel(self.Icon_Name_Widget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(40, 40))
        self.label_2.setMaximumSize(QSize(40, 40))
        self.label_2.setPixmap(QPixmap(u":/Image/database_preprocessing.png"))
        self.label_2.setScaledContents(True)

        self.horizontalLayout_2.addWidget(self.label_2)

        self.label_3 = QLabel(self.Icon_Name_Widget)
        self.label_3.setObjectName(u"label_3")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_3.setFont(font)

        self.horizontalLayout_2.addWidget(self.label_3)


        self.verticalLayout_4.addLayout(self.horizontalLayout_2)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setSpacing(15)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(-1, 15, -1, -1)
        self.Add_Data_2 = QPushButton(self.Icon_Name_Widget)
        self.Add_Data_2.setObjectName(u"Add_Data_2")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Add_Data_2.sizePolicy().hasHeightForWidth())
        self.Add_Data_2.setSizePolicy(sizePolicy)
        font1 = QFont()
        font1.setPointSize(9)
        self.Add_Data_2.setFont(font1)
        icon = QIcon()
        icon.addFile(u":/Image/add-database-128.png", QSize(), QIcon.Normal, QIcon.Off)
        icon.addFile(u":/Image/add-database-64_blue.png", QSize(), QIcon.Normal, QIcon.On)
        self.Add_Data_2.setIcon(icon)
        self.Add_Data_2.setCheckable(True)
        self.Add_Data_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.Add_Data_2)

        self.Data_Understanding_2 = QPushButton(self.Icon_Name_Widget)
        self.Data_Understanding_2.setObjectName(u"Data_Understanding_2")
        self.Data_Understanding_2.setFont(font1)
        icon1 = QIcon()
        icon1.addFile(u":/Image/data-configuration-64.png", QSize(), QIcon.Normal, QIcon.Off)
        icon1.addFile(u":/Image/data-configuration-64_ble.png", QSize(), QIcon.Normal, QIcon.On)
        self.Data_Understanding_2.setIcon(icon1)
        self.Data_Understanding_2.setCheckable(True)
        self.Data_Understanding_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.Data_Understanding_2)

        self.EDA_2 = QPushButton(self.Icon_Name_Widget)
        self.EDA_2.setObjectName(u"EDA_2")
        self.EDA_2.setFont(font1)
        icon2 = QIcon()
        icon2.addFile(u":/Image/data-encryption-64.png", QSize(), QIcon.Normal, QIcon.Off)
        icon2.addFile(u":/Image/data-encryption-64_blue.png", QSize(), QIcon.Normal, QIcon.On)
        self.EDA_2.setIcon(icon2)
        self.EDA_2.setCheckable(True)
        self.EDA_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.EDA_2)

        self.Data_Cleaning_2 = QPushButton(self.Icon_Name_Widget)
        self.Data_Cleaning_2.setObjectName(u"Data_Cleaning_2")
        self.Data_Cleaning_2.setFont(font1)
        icon3 = QIcon()
        icon3.addFile(u":/Image/database-2-64.png", QSize(), QIcon.Normal, QIcon.Off)
        icon3.addFile(u":/Image/database-2-64_blue.png", QSize(), QIcon.Normal, QIcon.On)
        self.Data_Cleaning_2.setIcon(icon3)
        self.Data_Cleaning_2.setCheckable(True)
        self.Data_Cleaning_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.Data_Cleaning_2)

        self.Data_Transformation_2 = QPushButton(self.Icon_Name_Widget)
        self.Data_Transformation_2.setObjectName(u"Data_Transformation_2")
        self.Data_Transformation_2.setFont(font1)
        icon4 = QIcon()
        icon4.addFile(u":/Image/accept-database-64.png", QSize(), QIcon.Normal, QIcon.Off)
        icon4.addFile(u":/Image/accept-database-64_blue.png", QSize(), QIcon.Normal, QIcon.On)
        self.Data_Transformation_2.setIcon(icon4)
        self.Data_Transformation_2.setCheckable(True)
        self.Data_Transformation_2.setAutoExclusive(True)

        self.verticalLayout_2.addWidget(self.Data_Transformation_2)


        self.verticalLayout_4.addLayout(self.verticalLayout_2)

        self.verticalSpacer_2 = QSpacerItem(20, 105, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)

        self.Parametres_2 = QPushButton(self.Icon_Name_Widget)
        self.Parametres_2.setObjectName(u"Parametres_2")
        self.Parametres_2.setFont(font1)
        icon5 = QIcon()
        icon5.addFile(u":/Image/settings_white.png", QSize(), QIcon.Normal, QIcon.Off)
        self.Parametres_2.setIcon(icon5)

        self.verticalLayout_4.addWidget(self.Parametres_2)


        self.gridLayout.addWidget(self.Icon_Name_Widget, 0, 1, 1, 1)

        self.Icon_Only_Widget = QWidget(self.centralwidget)
        self.Icon_Only_Widget.setObjectName(u"Icon_Only_Widget")
        self.Icon_Only_Widget.setStyleSheet(u"QWidget{\n"
"	background-color: rgb(31, 149, 239);\n"
"}\n"
"QPushButton{\n"
" color :white;\n"
" height: 15px;\n"
" border:none;\n"
" border-radius:10px;\n"
"}\n"
"QPushButton:Checked{\n"
" background-color:#F5FAFE;\n"
" color:#1F95EF;\n"
" font-weight:bold;\n"
"}")
        self.verticalLayout_3 = QVBoxLayout(self.Icon_Only_Widget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label = QLabel(self.Icon_Only_Widget)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(40, 40))
        self.label.setMaximumSize(QSize(40, 40))
        self.label.setPixmap(QPixmap(u":/Image/database_preprocessing.png"))
        self.label.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.label)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, 15, -1, -1)
        self.Add_Data_1 = QPushButton(self.Icon_Only_Widget)
        self.Add_Data_1.setObjectName(u"Add_Data_1")
        icon6 = QIcon()
        icon6.addFile(u":/Image/add-database-64.png", QSize(), QIcon.Normal, QIcon.Off)
        icon6.addFile(u":/Image/add-database-64_blue.png", QSize(), QIcon.Normal, QIcon.On)
        self.Add_Data_1.setIcon(icon6)
        self.Add_Data_1.setCheckable(True)
        self.Add_Data_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.Add_Data_1)

        self.Data_Understanding_1 = QPushButton(self.Icon_Only_Widget)
        self.Data_Understanding_1.setObjectName(u"Data_Understanding_1")
        self.Data_Understanding_1.setIcon(icon1)
        self.Data_Understanding_1.setCheckable(True)
        self.Data_Understanding_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.Data_Understanding_1)

        self.EDA_1 = QPushButton(self.Icon_Only_Widget)
        self.EDA_1.setObjectName(u"EDA_1")
        self.EDA_1.setIcon(icon2)
        self.EDA_1.setCheckable(True)
        self.EDA_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.EDA_1)

        self.Data_Cleaning_1 = QPushButton(self.Icon_Only_Widget)
        self.Data_Cleaning_1.setObjectName(u"Data_Cleaning_1")
        self.Data_Cleaning_1.setIcon(icon3)
        self.Data_Cleaning_1.setCheckable(True)
        self.Data_Cleaning_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.Data_Cleaning_1)

        self.Data_Transformation_1 = QPushButton(self.Icon_Only_Widget)
        self.Data_Transformation_1.setObjectName(u"Data_Transformation_1")
        self.Data_Transformation_1.setIcon(icon4)
        self.Data_Transformation_1.setCheckable(True)
        self.Data_Transformation_1.setAutoExclusive(True)

        self.verticalLayout.addWidget(self.Data_Transformation_1)


        self.verticalLayout_3.addLayout(self.verticalLayout)

        self.verticalSpacer = QSpacerItem(20, 105, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        self.Parametres_1 = QPushButton(self.Icon_Only_Widget)
        self.Parametres_1.setObjectName(u"Parametres_1")
        self.Parametres_1.setIcon(icon5)

        self.verticalLayout_3.addWidget(self.Parametres_1)


        self.gridLayout.addWidget(self.Icon_Only_Widget, 0, 0, 1, 1)

        self.Main_Menu = QWidget(self.centralwidget)
        self.Main_Menu.setObjectName(u"Main_Menu")
        self.verticalLayout_5 = QVBoxLayout(self.Main_Menu)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.widget = QWidget(self.Main_Menu)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_4 = QHBoxLayout(self.widget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.Menu = QPushButton(self.widget)
        self.Menu.setObjectName(u"Menu")
        self.Menu.setStyleSheet(u"border:none;")
        icon7 = QIcon()
        icon7.addFile(u":/Image/menu.png", QSize(), QIcon.Normal, QIcon.Off)
        self.Menu.setIcon(icon7)
        self.Menu.setIconSize(QSize(20, 20))
        self.Menu.setCheckable(True)

        self.horizontalLayout.addWidget(self.Menu)

        self.horizontalSpacer = QSpacerItem(228, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.Save = QPushButton(self.widget)
        self.Save.setObjectName(u"Save")
        self.Save.setStyleSheet(u"border:none;")
        icon8 = QIcon()
        icon8.addFile(u":/Image/save-as-64.png", QSize(), QIcon.Normal, QIcon.Off)
        self.Save.setIcon(icon8)
        self.Save.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.Save)


        self.horizontalLayout_4.addLayout(self.horizontalLayout)


        self.verticalLayout_5.addWidget(self.widget)

        self.stackedWidget = QStackedWidget(self.Main_Menu)
        self.stackedWidget.setObjectName(u"stackedWidget")
        font2 = QFont()
        font2.setItalic(True)
        self.stackedWidget.setFont(font2)
        self.stackedWidget.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.Add_Data = QWidget()
        self.Add_Data.setObjectName(u"Add_Data")
        self.tabWidget = QTabWidget(self.Add_Data)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(10, 40, 391, 252))
        self.tabWidget.setElideMode(Qt.ElideMiddle)
        self.tabWidget.setUsesScrollButtons(False)
        self.tabWidget.setDocumentMode(True)
        self.tabWidget.setTabsClosable(False)
        self.tabWidget.setMovable(False)
        self.tabWidget.setTabBarAutoHide(False)
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.gridLayout_2 = QGridLayout(self.tab_3)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_4 = QLabel(self.tab_3)
        self.label_4.setObjectName(u"label_4")
        font3 = QFont()
        font3.setPointSize(8)
        self.label_4.setFont(font3)

        self.gridLayout_2.addWidget(self.label_4, 0, 0, 1, 1)

        self.spinBox = QSpinBox(self.tab_3)
        self.spinBox.setObjectName(u"spinBox")

        self.gridLayout_2.addWidget(self.spinBox, 0, 1, 1, 1)

        self.pushButton_2 = QPushButton(self.tab_3)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setFont(font3)

        self.gridLayout_2.addWidget(self.pushButton_2, 0, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(244, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_3, 0, 3, 1, 1)

        self.tableWidget = QTableWidget(self.tab_3)
        self.tableWidget.setObjectName(u"tableWidget")

        self.gridLayout_2.addWidget(self.tableWidget, 1, 0, 1, 4)

        self.tabWidget.addTab(self.tab_3, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.tabWidget.addTab(self.tab_4, "")
        self.layoutWidget = QWidget(self.Add_Data)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(12, 11, 371, 22))
        self.horizontalLayout_6 = QHBoxLayout(self.layoutWidget)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.pushButton = QPushButton(self.layoutWidget)
        self.pushButton.setObjectName(u"pushButton")
        font4 = QFont()
        font4.setPointSize(8)
        font4.setBold(True)
        self.pushButton.setFont(font4)

        self.horizontalLayout_6.addWidget(self.pushButton)

        self.horizontalSpacer_2 = QSpacerItem(288, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_2)

        self.stackedWidget.addWidget(self.Add_Data)
        self.data_Understanding = QWidget()
        self.data_Understanding.setObjectName(u"data_Understanding")
        self.comboBox = QComboBox(self.data_Understanding)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(10, 10, 181, 22))
        self.layoutWidget1 = QWidget(self.data_Understanding)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(10, 50, 191, 141))
        self.verticalLayout_6 = QVBoxLayout(self.layoutWidget1)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.labelSummary = QLabel(self.layoutWidget1)
        self.labelSummary.setObjectName(u"labelSummary")

        self.verticalLayout_6.addWidget(self.labelSummary)

        self.tableWidgetStats = QTableWidget(self.layoutWidget1)
        self.tableWidgetStats.setObjectName(u"tableWidgetStats")

        self.verticalLayout_6.addWidget(self.tableWidgetStats)

        self.stackedWidget.addWidget(self.data_Understanding)
        self.EDA = QWidget()
        self.EDA.setObjectName(u"EDA")
        self.comboBox_2 = QComboBox(self.EDA)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")
        self.comboBox_2.setGeometry(QRect(10, 10, 201, 22))
        font5 = QFont()
        font5.setFamilies([u"Times New Roman"])
        font5.setPointSize(10)
        font5.setBold(False)
        font5.setItalic(False)
        self.comboBox_2.setFont(font5)
        self.comboBox_6 = QComboBox(self.EDA)
        self.comboBox_6.setObjectName(u"comboBox_6")
        self.comboBox_6.setGeometry(QRect(140, 90, 111, 21))
        self.textEdit = QTextEdit(self.EDA)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(30, 130, 361, 131))
        font6 = QFont()
        font6.setPointSize(10)
        font6.setItalic(False)
        font6.setUnderline(False)
        font6.setStrikeOut(False)
        self.textEdit.setFont(font6)
        self.pushButton_3 = QPushButton(self.EDA)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(310, 60, 61, 21))
        font7 = QFont()
        font7.setFamilies([u"Sitka Small Semibold"])
        font7.setBold(True)
        self.pushButton_3.setFont(font7)
        self.layoutWidget2 = QWidget(self.EDA)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(23, 63, 231, 20))
        self.horizontalLayout_5 = QHBoxLayout(self.layoutWidget2)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.layoutWidget2)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_5.addWidget(self.label_5)

        self.comboBox_5 = QComboBox(self.layoutWidget2)
        self.comboBox_5.setObjectName(u"comboBox_5")

        self.horizontalLayout_5.addWidget(self.comboBox_5)

        self.stackedWidget.addWidget(self.EDA)
        self.Data_Cleaning = QWidget()
        self.Data_Cleaning.setObjectName(u"Data_Cleaning")
        self.pushButton_4 = QPushButton(self.Data_Cleaning)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setGeometry(QRect(80, 120, 101, 21))
        font8 = QFont()
        font8.setPointSize(10)
        font8.setItalic(False)
        font8.setUnderline(False)
        self.pushButton_4.setFont(font8)
        self.layoutWidget3 = QWidget(self.Data_Cleaning)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(10, 20, 151, 81))
        self.verticalLayout_8 = QVBoxLayout(self.layoutWidget3)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label_6 = QLabel(self.layoutWidget3)
        self.label_6.setObjectName(u"label_6")
        font9 = QFont()
        font9.setBold(True)
        font9.setUnderline(True)
        self.label_6.setFont(font9)

        self.verticalLayout_8.addWidget(self.label_6)

        self.label_7 = QLabel(self.layoutWidget3)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font9)

        self.verticalLayout_8.addWidget(self.label_7)

        self.layoutWidget4 = QWidget(self.Data_Cleaning)
        self.layoutWidget4.setObjectName(u"layoutWidget4")
        self.layoutWidget4.setGeometry(QRect(180, 20, 171, 81))
        self.verticalLayout_9 = QVBoxLayout(self.layoutWidget4)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.comboBox_missing_values = QComboBox(self.layoutWidget4)
        self.comboBox_missing_values.addItem("")
        self.comboBox_missing_values.addItem("")
        self.comboBox_missing_values.addItem("")
        self.comboBox_missing_values.addItem("")
        self.comboBox_missing_values.setObjectName(u"comboBox_missing_values")

        self.verticalLayout_9.addWidget(self.comboBox_missing_values)

        self.comboBox_outliers = QComboBox(self.layoutWidget4)
        self.comboBox_outliers.addItem("")
        self.comboBox_outliers.addItem("")
        self.comboBox_outliers.setObjectName(u"comboBox_outliers")

        self.verticalLayout_9.addWidget(self.comboBox_outliers)

        self.stackedWidget.addWidget(self.Data_Cleaning)
        self.Data_Transformation = QWidget()
        self.Data_Transformation.setObjectName(u"Data_Transformation")
        self.layoutWidget5 = QWidget(self.Data_Transformation)
        self.layoutWidget5.setObjectName(u"layoutWidget5")
        self.layoutWidget5.setGeometry(QRect(12, 20, 111, 81))
        self.verticalLayout_10 = QVBoxLayout(self.layoutWidget5)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.label_8 = QLabel(self.layoutWidget5)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font9)

        self.verticalLayout_10.addWidget(self.label_8)

        self.label_9 = QLabel(self.layoutWidget5)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font9)

        self.verticalLayout_10.addWidget(self.label_9)

        self.layoutWidget6 = QWidget(self.Data_Transformation)
        self.layoutWidget6.setObjectName(u"layoutWidget6")
        self.layoutWidget6.setGeometry(QRect(140, 20, 211, 81))
        self.verticalLayout_11 = QVBoxLayout(self.layoutWidget6)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.comboBox_4 = QComboBox(self.layoutWidget6)
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_4.addItem("")
        self.comboBox_4.setObjectName(u"comboBox_4")
        font10 = QFont()
        font10.setFamilies([u"Times New Roman"])
        font10.setPointSize(10)
        self.comboBox_4.setFont(font10)

        self.verticalLayout_11.addWidget(self.comboBox_4)

        self.comboBox_7 = QComboBox(self.layoutWidget6)
        self.comboBox_7.addItem("")
        self.comboBox_7.addItem("")
        self.comboBox_7.addItem("")
        self.comboBox_7.addItem("")
        self.comboBox_7.setObjectName(u"comboBox_7")
        self.comboBox_7.setFont(font10)

        self.verticalLayout_11.addWidget(self.comboBox_7)

        self.pushButton_5 = QPushButton(self.Data_Transformation)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setGeometry(QRect(80, 120, 101, 21))
        self.pushButton_5.setFont(font8)
        self.stackedWidget.addWidget(self.Data_Transformation)

        self.verticalLayout_5.addWidget(self.stackedWidget)


        self.gridLayout.addWidget(self.Main_Menu, 0, 2, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.Menu.toggled.connect(self.Icon_Only_Widget.setHidden)
        self.Menu.toggled.connect(self.Icon_Name_Widget.setVisible)
        self.Data_Transformation_1.toggled.connect(self.Data_Transformation_2.setChecked)
        self.Data_Cleaning_1.toggled.connect(self.Data_Cleaning_2.setChecked)
        self.EDA_1.toggled.connect(self.EDA_2.setChecked)
        self.Data_Understanding_1.toggled.connect(self.Data_Understanding_2.setChecked)
        self.Add_Data_1.toggled.connect(self.Add_Data_2.setChecked)
        self.Add_Data_2.toggled.connect(self.Add_Data_1.setChecked)
        self.Data_Understanding_2.toggled.connect(self.Data_Understanding_1.setChecked)
        self.EDA_2.toggled.connect(self.EDA_1.setChecked)
        self.Data_Cleaning_2.toggled.connect(self.Data_Cleaning_1.setChecked)
        self.Data_Transformation_2.toggled.connect(self.Data_Transformation_1.setChecked)

        self.stackedWidget.setCurrentIndex(1)
        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_2.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"SideBar", None))
        self.Add_Data_2.setText(QCoreApplication.translate("MainWindow", u"Add Data", None))
        self.Data_Understanding_2.setText(QCoreApplication.translate("MainWindow", u"Data Understanding", None))
        self.EDA_2.setText(QCoreApplication.translate("MainWindow", u"EDA", None))
        self.Data_Cleaning_2.setText(QCoreApplication.translate("MainWindow", u"Data Cleaning", None))
        self.Data_Transformation_2.setText(QCoreApplication.translate("MainWindow", u"Data Transformation", None))
        self.Parametres_2.setText(QCoreApplication.translate("MainWindow", u"Parameters", None))
        self.label.setText("")
        self.Add_Data_1.setText("")
        self.Data_Understanding_1.setText("")
        self.EDA_1.setText("")
        self.Data_Cleaning_1.setText("")
        self.Data_Transformation_1.setText("")
        self.Parametres_1.setText("")
        self.Menu.setText("")
        self.Save.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Columns :", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Show", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"DataSet", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("MainWindow", u"Tab 2", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Load Data", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"Shape of data", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"Types of data", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"Describe Method", None))
        self.comboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"Missing Values", None))

        self.labelSummary.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.comboBox_2.setItemText(0, QCoreApplication.translate("MainWindow", u"Skewness Test", None))
        self.comboBox_2.setItemText(1, QCoreApplication.translate("MainWindow", u"Kurtosis Test", None))
        self.comboBox_2.setItemText(2, QCoreApplication.translate("MainWindow", u"Normality Test", None))
        self.comboBox_2.setItemText(3, QCoreApplication.translate("MainWindow", u"Kolmogorov Smirnov Test", None))
        self.comboBox_2.setItemText(4, QCoreApplication.translate("MainWindow", u"Pearson Correlation", None))
        self.comboBox_2.setItemText(5, QCoreApplication.translate("MainWindow", u"Spearmann Correlation", None))
        self.comboBox_2.setItemText(6, QCoreApplication.translate("MainWindow", u"Anova Test", None))

        self.textEdit.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'MS Shell Dlg 2'; font-size:10pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"Execute", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Select Columns :", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"Update Table", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Handling Missing Values :", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Removing Outliers :", None))
        self.comboBox_missing_values.setItemText(0, QCoreApplication.translate("MainWindow", u"Drop Method", None))
        self.comboBox_missing_values.setItemText(1, QCoreApplication.translate("MainWindow", u"Fill Mean", None))
        self.comboBox_missing_values.setItemText(2, QCoreApplication.translate("MainWindow", u"Fill Median", None))
        self.comboBox_missing_values.setItemText(3, QCoreApplication.translate("MainWindow", u"Fill Mode", None))

        self.comboBox_outliers.setItemText(0, QCoreApplication.translate("MainWindow", u"Z-Score Method", None))
        self.comboBox_outliers.setItemText(1, QCoreApplication.translate("MainWindow", u"IQR Method", None))

        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Numerical Data :", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Categorical Data :", None))
        self.comboBox_4.setItemText(0, QCoreApplication.translate("MainWindow", u"Min Max Normalization", None))
        self.comboBox_4.setItemText(1, QCoreApplication.translate("MainWindow", u"Z-score Standardization", None))
        self.comboBox_4.setItemText(2, QCoreApplication.translate("MainWindow", u"Discretization", None))
        self.comboBox_4.setItemText(3, QCoreApplication.translate("MainWindow", u"Robust Scaling", None))

        self.comboBox_7.setItemText(0, QCoreApplication.translate("MainWindow", u"Binary Encoding", None))
        self.comboBox_7.setItemText(1, QCoreApplication.translate("MainWindow", u"Ordinal Encoding", None))
        self.comboBox_7.setItemText(2, QCoreApplication.translate("MainWindow", u"Label Encoding", None))
        self.comboBox_7.setItemText(3, QCoreApplication.translate("MainWindow", u"One Hot Encoding", None))

        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"Update Table", None))
    # retranslateUi

