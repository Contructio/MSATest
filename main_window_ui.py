# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QMainWindow, QPlainTextEdit,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)

from LineNumberArea import LineNumberArea

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1021, 750)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setEnabled(True)
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.top_bar = QHBoxLayout()
        self.top_bar.setSpacing(6)
        self.top_bar.setObjectName(u"top_bar")
        self.top_bar.setContentsMargins(6, 6, 6, 6)
        self.fileBrowse = QPushButton(self.centralwidget)
        self.fileBrowse.setObjectName(u"fileBrowse")
        self.fileBrowse.setMinimumSize(QSize(0, 40))
        self.fileBrowse.setMaximumSize(QSize(16777215, 40))

        self.top_bar.addWidget(self.fileBrowse)

        self.filterShow = QPushButton(self.centralwidget)
        self.filterShow.setObjectName(u"filterShow")
        self.filterShow.setMinimumSize(QSize(40, 40))
        self.filterShow.setMaximumSize(QSize(40, 40))
        self.filterShow.setCheckable(True)
        self.filterShow.setChecked(False)

        self.top_bar.addWidget(self.filterShow)


        self.verticalLayout_2.addLayout(self.top_bar)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(6, 6, 6, 6)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lineNumberArea = LineNumberArea(self.centralwidget)
        self.lineNumberArea.setObjectName(u"lineNumberArea")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lineNumberArea.sizePolicy().hasHeightForWidth())
        self.lineNumberArea.setSizePolicy(sizePolicy)
        self.lineNumberArea.setMinimumSize(QSize(40, 40))
        self.lineNumberArea.setMaximumSize(QSize(40, 16777215))

        self.horizontalLayout.addWidget(self.lineNumberArea)

        self.codeField = QPlainTextEdit(self.centralwidget)
        self.codeField.setObjectName(u"codeField")
        self.codeField.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        self.codeField.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.codeField.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.codeField.setReadOnly(True)

        self.horizontalLayout.addWidget(self.codeField)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.fileBrowse.setText("")
        self.filterShow.setText("")
        self.codeField.setPlainText("")
    # retranslateUi

