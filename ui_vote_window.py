from PyQt6 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(500, 320)

        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")

        self.lblTitle = QtWidgets.QLabel(parent=self.centralwidget)
        self.lblTitle.setObjectName("lblTitle")
        font = QtGui.QFont()
        font.setPointSize(14)
        self.lblTitle.setFont(font)
        self.lblTitle.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignVCenter
        )
        self.verticalLayout.addWidget(self.lblTitle)

        self.voterIdRow = QtWidgets.QHBoxLayout()
        self.voterIdRow.setObjectName("voterIdRow")

        self.lblVoterId = QtWidgets.QLabel(parent=self.centralwidget)
        self.lblVoterId.setObjectName("lblVoterId")
        self.voterIdRow.addWidget(self.lblVoterId)

        self.lineVoterId = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineVoterId.setObjectName("lineVoterId")
        self.voterIdRow.addWidget(self.lineVoterId)

        self.verticalLayout.addLayout(self.voterIdRow)

        self.voteButtonsRow = QtWidgets.QHBoxLayout()
        self.voteButtonsRow.setObjectName("voteButtonsRow")

        self.btnVoteJohn = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnVoteJohn.setObjectName("btnVoteJohn")
        self.voteButtonsRow.addWidget(self.btnVoteJohn)

        self.btnVoteJane = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnVoteJane.setObjectName("btnVoteJane")
        self.voteButtonsRow.addWidget(self.btnVoteJane)

        self.btnVoteAlex = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnVoteAlex.setObjectName("btnVoteAlex")
        self.voteButtonsRow.addWidget(self.btnVoteAlex)

        self.btnVoteMaria = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnVoteMaria.setObjectName("btnVoteMaria")
        self.voteButtonsRow.addWidget(self.btnVoteMaria)

        self.verticalLayout.addLayout(self.voteButtonsRow)

        self.lblResults = QtWidgets.QLabel(parent=self.centralwidget)
        self.lblResults.setObjectName("lblResults")
        self.lblResults.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignVCenter
        )
        self.verticalLayout.addWidget(self.lblResults)

        self.bottomButtonsRow = QtWidgets.QHBoxLayout()
        self.bottomButtonsRow.setObjectName("bottomButtonsRow")

        self.btnShowResults = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnShowResults.setObjectName("btnShowResults")
        self.bottomButtonsRow.addWidget(self.btnShowResults)

        self.btnReset = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnReset.setObjectName("btnReset")
        self.bottomButtonsRow.addWidget(self.btnReset)

        self.verticalLayout.addLayout(self.bottomButtonsRow)

        MainWindow.setCentralWidget(self.centralwidget)

        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setObjectName("menubar")
        self.menubar.setGeometry(QtCore.QRect(0, 0, 500, 22))
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Voting System"))
        self.lblTitle.setText(_translate("MainWindow", "Simple Voting System"))
        self.lblVoterId.setText(_translate("MainWindow", "Voter ID:"))
        self.btnVoteJohn.setText(_translate("MainWindow", "Vote for John"))
        self.btnVoteJane.setText(_translate("MainWindow", "Vote for Jane"))
        self.btnVoteAlex.setText(_translate("MainWindow", "Vote for Alex"))
        self.btnVoteMaria.setText(_translate("MainWindow", "Vote for Maria"))
        self.lblResults.setText(
            _translate(
                "MainWindow",
                "John – 0, Jane – 0, Alex – 0, Maria – 0, Total – 0",
            )
        )
        self.btnShowResults.setText(_translate("MainWindow", "Show Results"))
        self.btnReset.setText(_translate("MainWindow", "Reset"))
