# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'interfaceVkDHtA.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QWidget)

class Ui_Resultatscolaire(object):
    def setupUi(self, Resultatscolaire):
        if not Resultatscolaire.objectName():
            Resultatscolaire.setObjectName(u"Resultatscolaire")
        Resultatscolaire.resize(450, 450)
        Resultatscolaire.setMinimumSize(QSize(450, 450))
        Resultatscolaire.setMaximumSize(QSize(450, 450))
        font = QFont()
        font.setPointSize(22)
        font.setBold(False)
        Resultatscolaire.setFont(font)
        Resultatscolaire.setStyleSheet(u"background: #7AB8C7;\n"
"border-radius: 15px;\n"
"")
        self.centralwidget = QWidget(Resultatscolaire)
        self.centralwidget.setObjectName(u"centralwidget")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(40, 10, 351, 371))
        self.frame.setStyleSheet(u"background-color: white; \n"
"border-radius: 20px;")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setGeometry(QRect(80, 10, 181, 41))
        self.frame_2.setStyleSheet(u"background-color: #7AB8C7;")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.label = QLabel(self.frame_2)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(40, 10, 131, 21))
        font1 = QFont()
        font1.setFamilies([u"8514oem"])
        font1.setPointSize(50)
        self.label.setFont(font1)
        self.label.setTextFormat(Qt.TextFormat.RichText)
        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(30, 120, 91, 21))
        font2 = QFont()
        font2.setFamilies([u"Agency FB"])
        font2.setPointSize(14)
        font2.setBold(False)
        self.label_3.setFont(font2)
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lineEdit_math = QLineEdit(self.frame)
        self.lineEdit_math.setObjectName(u"lineEdit_math")
        self.lineEdit_math.setGeometry(QRect(130, 90, 113, 21))
        self.lineEdit_math.setStyleSheet(u"background-color: #7AB8C7;")
        self.lineEdit_informatique = QLineEdit(self.frame)
        self.lineEdit_informatique.setObjectName(u"lineEdit_informatique")
        self.lineEdit_informatique.setGeometry(QRect(130, 120, 113, 21))
        self.lineEdit_informatique.setStyleSheet(u"background-color: #7AB8C7;")
        self.lineEdit_anglais = QLineEdit(self.frame)
        self.lineEdit_anglais.setObjectName(u"lineEdit_anglais")
        self.lineEdit_anglais.setGeometry(QRect(130, 150, 113, 21))
        self.lineEdit_anglais.setStyleSheet(u"background-color: #7AB8C7;")
        self.lineEdit_science = QLineEdit(self.frame)
        self.lineEdit_science.setObjectName(u"lineEdit_science")
        self.lineEdit_science.setGeometry(QRect(130, 180, 113, 21))
        self.lineEdit_science.setStyleSheet(u"background-color: #7AB8C7;")
        self.lineEdit_arabe = QLineEdit(self.frame)
        self.lineEdit_arabe.setObjectName(u"lineEdit_arabe")
        self.lineEdit_arabe.setGeometry(QRect(130, 210, 113, 21))
        self.lineEdit_arabe.setStyleSheet(u"background-color: #7AB8C7;")
        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(50, 90, 49, 21))
        self.label_2.setFont(font2)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_4 = QLabel(self.frame)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(50, 150, 49, 21))
        font3 = QFont()
        font3.setFamilies([u"Agency FB"])
        font3.setPointSize(14)
        self.label_4.setFont(font3)
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_5 = QLabel(self.frame)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(50, 180, 49, 16))
        self.label_5.setFont(font3)
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_6 = QLabel(self.frame)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(50, 210, 49, 16))
        self.label_6.setFont(font3)
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.pushButton = QPushButton(self.frame)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(90, 250, 191, 41))
        font4 = QFont()
        font4.setFamilies([u"Agency FB"])
        font4.setPointSize(14)
        font4.setBold(True)
        self.pushButton.setFont(font4)
        self.pushButton.setStyleSheet(u"background-color: #5CB85C;\n"
"   color: white;\n"
"   border-radius: 20px;\n"
"   padding: 12px 30px;")
        self.label_7 = QLabel(self.frame)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(60, 60, 251, 16))
        font5 = QFont()
        font5.setFamilies([u"Agency FB"])
        font5.setPointSize(15)
        font5.setBold(True)
        self.label_7.setFont(font5)
        self.label_result = QLineEdit(self.frame)
        self.label_result.setObjectName(u"label_result")
        self.label_result.setGeometry(QRect(10, 310, 321, 31))
        font6 = QFont()
        font6.setFamilies([u"Agency FB"])
        font6.setPointSize(16)
        self.label_result.setFont(font6)
        Resultatscolaire.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Resultatscolaire)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 450, 33))
        Resultatscolaire.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Resultatscolaire)
        self.statusbar.setObjectName(u"statusbar")
        Resultatscolaire.setStatusBar(self.statusbar)

        self.retranslateUi(Resultatscolaire)

        QMetaObject.connectSlotsByName(Resultatscolaire)
    # setupUi

    def retranslateUi(self, Resultatscolaire):
        Resultatscolaire.setWindowTitle(QCoreApplication.translate("Resultatscolaire", u"R\u00e9sultat scolaire", None))
        self.label.setText(QCoreApplication.translate("Resultatscolaire", u"Bienvenue !", None))
        self.label_3.setText(QCoreApplication.translate("Resultatscolaire", u"Informatique:", None))
        self.label_2.setText(QCoreApplication.translate("Resultatscolaire", u"Math:", None))
        self.label_4.setText(QCoreApplication.translate("Resultatscolaire", u"Anglais:", None))
        self.label_5.setText(QCoreApplication.translate("Resultatscolaire", u"Science:", None))
        self.label_6.setText(QCoreApplication.translate("Resultatscolaire", u"Arabe:", None))
        self.pushButton.setText(QCoreApplication.translate("Resultatscolaire", u"Voir votre r\u00e9sultat", None))
        self.label_7.setText(QCoreApplication.translate("Resultatscolaire", u"Veuillez saisir vos notes ci-dessous.", None))
    # retranslateUi


