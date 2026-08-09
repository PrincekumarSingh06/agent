import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("My Linux App")
window.resize(500, 300)

layout = QVBoxLayout()

label = QLabel("Hello Linux!")
label.setStyleSheet("font-size: 30px;")

layout.addWidget(label)
window.setLayout(layout)

window.show()

sys.exit(app.exec())