import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QPushButton, QGridLayout, \
    QHBoxLayout


class Calculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rechner")
        self.resize(300, 400)

        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)

        self.masterLayout = QVBoxLayout()
        self.Qline = QLineEdit(self)
        self.masterLayout.addWidget(self.Qline)

        self.layout2 = QGridLayout()
        self.buttons = [
            '7', '8', '9', '+',
            '4', '5', '6', '-',
            '3', '2', '1', '*',
            '.', '0', '=', '/'
        ]

        row, col = 0, 0
        for i in self.buttons:
            button = QPushButton(i)
            button.clicked.connect(self.rechner)
            self.layout2.addWidget(button, row, col)
            col += 1
            if col > 3:
                row += 1
                col = 0

        self.buttonClear = QPushButton('Clear')
        self.buttonClear.clicked.connect(self.rechner)
        self.layout3 = QHBoxLayout()
        self.layout3.addWidget(self.buttonClear)

        self.masterLayout.addLayout(self.layout2)
        self.masterLayout.addLayout(self.layout3)
        centralWidget.setLayout(self.masterLayout)

    def rechner(self):
        button = self.sender()
        text = button.text()

        if text == '=':
            expression = self.Qline.text()
            try:
                result = eval(expression)
                self.Qline.setText(str(result))
            except Exception as e:
                self.Qline.setText("Error")

        elif text == 'Clear':
            self.Qline.clear()
        else:
            currentText = self.Qline.text()
            self.Qline.setText(currentText + text)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())