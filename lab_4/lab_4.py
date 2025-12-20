import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import csv


def load_annotation() -> pd.DataFrame:
    """
    Открывает файл аннотации из lab_2 и возвращает DataFrame.
    
    Функция читает CSV файл с аннотацией, проверяет существование файлов изображений
    и создает DataFrame с двумя колонками: абсолютный и относительный пути.
    
    Returns:
        pd.DataFrame: DataFrame с колонками ['absolute_path', 'relative_path']
    """
    lab2_annotation = Path(__file__).parent.parent / 'lab_2' / 'annotation.csv'
    
    if not lab2_annotation.exists():
        raise FileNotFoundError("Аннотация lab_2 не найдена")
    
    data = []
    with open(lab2_annotation, 'r', encoding='utf-8-sig') as f:
        reader = csv.reader(f, delimiter=';')
        for row in reader:
            if len(row) >= 3:
                abs_path = Path(row[1].strip())
                if abs_path.exists():
                    data.append({
                        'absolute_path': abs_path,
                        'relative_path': row[2].strip()
                    })
    
    return pd.DataFrame(data)

