# main_window.py
import sys
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

# Импорт итератора из lab_2
current_dir = Path(__file__).parent
lab2_dir = current_dir.parent / 'lab_2'

if lab2_dir.exists():
    sys.path.insert(0, str(lab2_dir))
    from lab_2 import ImageFileIterator
else:
    raise RuntimeError(f"Папка lab_2 не найдена: {lab2_dir}")


class ImageViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.paths = []
        self.index = 0
        self.init_ui()



