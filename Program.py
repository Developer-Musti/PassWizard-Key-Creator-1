import sys
import random
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,
    QSpinBox, QCheckBox, QProgressBar
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor

class PassWizard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PassWizard 1")
        self.setFixedSize(450, 300)  # Pencere artık sabit boyutta
        self.setStyleSheet("background-color: #2E3440; color: #D8DEE9;")
        self.initUI()


    def initUI(self):
        layout = QVBoxLayout()

        # Başlık
        title = QLabel("PassWizard Key Creator")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Şifre uzunluğu
        length_layout = QHBoxLayout()
        length_label = QLabel("Şifre Uzunluğu:")
        self.length_spin = QSpinBox()
        self.length_spin.setRange(4, 64)
        self.length_spin.setValue(12)
        length_layout.addWidget(length_label)
        length_layout.addWidget(self.length_spin)
        layout.addLayout(length_layout)

        # Seçenekler
        self.uppercase_cb = QCheckBox("Büyük Harf")
        self.uppercase_cb.setChecked(True)
        self.lowercase_cb = QCheckBox("Küçük Harf")
        self.lowercase_cb.setChecked(True)
        self.numbers_cb = QCheckBox("Rakam")
        self.numbers_cb.setChecked(True)
        self.symbols_cb = QCheckBox("Sembol")
        self.symbols_cb.setChecked(True)

        for cb in [self.uppercase_cb, self.lowercase_cb, self.numbers_cb, self.symbols_cb]:
            cb.setStyleSheet("QCheckBox { margin: 5px; }")
            layout.addWidget(cb)

        # Şifre gösterimi
        self.password_output = QLineEdit()
        self.password_output.setReadOnly(True)
        self.password_output.setFont(QFont("Consolas", 12))
        self.password_output.setStyleSheet("background-color: #3B4252; color: #ECEFF4; padding: 5px;")
        layout.addWidget(self.password_output)

        # Güç göstergesi
        self.strength_bar = QProgressBar()
        self.strength_bar.setTextVisible(True)
        self.strength_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #4C566A;
                border-radius: 5px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #88C0D0;
                width: 10px;
            }
        """)
        layout.addWidget(self.strength_bar)

        # Butonlar
        btn_layout = QHBoxLayout()
        generate_btn = QPushButton("Şifre Üret")
        generate_btn.clicked.connect(self.generate_password)
        generate_btn.setStyleSheet("background-color: #5E81AC; color: white; padding: 5px; border-radius: 5px;")
        copy_btn = QPushButton("Kopyala")
        copy_btn.clicked.connect(self.copy_password)
        copy_btn.setStyleSheet("background-color: #A3BE8C; color: white; padding: 5px; border-radius: 5px;")
        btn_layout.addWidget(generate_btn)
        btn_layout.addWidget(copy_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def generate_password(self):
        length = self.length_spin.value()
        chars = ""
        if self.uppercase_cb.isChecked():
            chars += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if self.lowercase_cb.isChecked():
            chars += "abcdefghijklmnopqrstuvwxyz"
        if self.numbers_cb.isChecked():
            chars += "0123456789"
        if self.symbols_cb.isChecked():
            chars += "!@#$%^&*()-_=+[]{}|;:,.<>/?"

        if not chars:
            self.password_output.setText("Lütfen en az bir seçenek seçin!")
            self.strength_bar.setValue(0)
            return

        password = ''.join(random.choice(chars) for _ in range(length))
        self.password_output.setText(password)
        self.update_strength(password)

        # Otomatik kopyalama
        self.copy_password()

    def update_strength(self, password):
        score = 0
        if any(c.islower() for c in password): score += 1
        if any(c.isupper() for c in password): score += 1
        if any(c.isdigit() for c in password): score += 1
        if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>/?" for c in password): score += 1
        if len(password) >= 12: score += 1

        percent = score * 20
        self.strength_bar.setValue(percent)

        if percent <= 40:
            self.strength_bar.setFormat("Zayıf")
            self.strength_bar.setStyleSheet("QProgressBar::chunk { background-color: #BF616A; }")
        elif percent <= 80:
            self.strength_bar.setFormat("Orta")
            self.strength_bar.setStyleSheet("QProgressBar::chunk { background-color: #EBCB8B; }")
        else:
            self.strength_bar.setFormat("Güçlü")
            self.strength_bar.setStyleSheet("QProgressBar::chunk { background-color: #A3BE8C; }")

    def copy_password(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(self.password_output.text())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PassWizard()
    window.show()
    sys.exit(app.exec())
