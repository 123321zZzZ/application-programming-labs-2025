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



    def init_ui(self):
        self.setWindowTitle("Adobe_Photoshop")
        self.setGeometry(100, 100, 1000, 600)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Кнопки
        btn_layout = QHBoxLayout()
        
        self.btn_load_csv = QPushButton("Загрузить аннотацию (CSV)")
        self.btn_load_csv.clicked.connect(self.load_csv)
        
        self.btn_load_folder = QPushButton("Загрузить папку")
        self.btn_load_folder.clicked.connect(self.load_folder)
        
        # Добавляем кнопки навигации сразу (но disabled)
        self.prev_btn = QPushButton("◀ Назад")
        self.next_btn = QPushButton("Вперёд ▶")
        self.prev_btn.clicked.connect(self.prev_image)
        self.next_btn.clicked.connect(self.next_image)
        self.prev_btn.setEnabled(False)  # ← НЕАКТИВНЫЕ
        self.next_btn.setEnabled(False)  # ← НЕАКТИВНЫЕ
        
        btn_layout.addWidget(self.btn_load_csv)
        btn_layout.addWidget(self.btn_load_folder)
        btn_layout.addWidget(self.prev_btn)
        btn_layout.addWidget(self.next_btn)
        
        layout.addLayout(btn_layout)

        

        # Изображение
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.image_label)

        self.update_buttons()

    def load_dataset(self, source_path: Path):
        """Загружает датасет через итератор"""
        try:
            iterator = ImageFileIterator(source_path)
            self.paths = list(iterator)
            if not self.paths:
                QMessageBox.warning(self, "Пусто", "Изображения не найдены")
                return
            self.index = 0
            self.show_current_image()
            self.update_buttons()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))

    def load_csv(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выберите аннотацию CSV", "", "CSV (*.csv)")
        if path:
            self.load_dataset(Path(path))

    def load_folder(self):
        path = QFileDialog.getExistingDirectory(self, "Выберите папку")
        if path:
            self.load_dataset(Path(path))

    def show_current_image(self):
        if not self.paths:
            return
        img_path = self.paths[self.index]
        pixmap = QPixmap(str(img_path))
        if pixmap.isNull():
            self.image_label.setText("Ошибка загрузки изображения")
        else:
            # Масштабируем с сохранением пропорций
            scaled = pixmap.scaled(
                self.image_label.size() * 0.9,  
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.image_label.setPixmap(scaled)
       

    def update_buttons(self):
        has_images = len(self.paths) > 0
        
        if has_images:
            self.prev_btn.setEnabled(self.index > 0)
            self.next_btn.setEnabled(self.index < len(self.paths) - 1)

  
    def next_image(self):
        if self.index < len(self.paths) - 1:
            self.index += 1
            self.show_current_image()
            self.update_buttons()

    def prev_image(self):
        if self.index > 0:
            self.index -= 1
            self.show_current_image()
            self.update_buttons()


def main():
    app = QApplication(sys.argv)
    viewer = ImageViewer()
    viewer.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()