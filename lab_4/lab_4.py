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

def add_brightness_ranges(df: pd.DataFrame) -> pd.DataFrame:
    """
    Добавляет колонки с диапазоном яркости по каналам R, G, B.
    
    Для каждого изображения вычисляет разницу между максимальным и минимальным 
    значением пикселей в каждом цветовом канале.
    
    Args:
        df (pd.DataFrame): Входной DataFrame с путями к изображениям
        
    Returns:
        pd.DataFrame: DataFrame с добавленными колонками диапазонов яркости
    """
    ranges_r, ranges_g, ranges_b = [], [], []
    
    for path in df['absolute_path']:
        img = cv2.imread(str(path))
        if img is not None:
            # OpenCV: BGR формат
            # Каналы: [0]=B (синий), [1]=G (зеленый), [2]=R (красный)
            ranges_b.append(int(img[:, :, 0].max() - img[:, :, 0].min()))
            ranges_g.append(int(img[:, :, 1].max() - img[:, :, 1].min()))
            ranges_r.append(int(img[:, :, 2].max() - img[:, :, 2].min()))
    
    df = df.copy()
    df['range_r'] = ranges_r
    df['range_g'] = ranges_g
    df['range_b'] = ranges_b
    return df



def sort_df(df: pd.DataFrame, column: str = 'range_r') -> pd.DataFrame:
    """
    Сортирует DataFrame по указанной колонке в порядке убывания.
    
    Args:
        df (pd.DataFrame): Входной DataFrame
        column (str): Название колонки для сортировки
        
    Returns:
        pd.DataFrame: Отсортированный DataFrame с новыми индексами
    """
    return df.sort_values(by=column, ascending=False).reset_index(drop=True)



def filter_df(df: pd.DataFrame, min_value: int = 100, channel: str = 'r') -> pd.DataFrame:
    """
    Фильтрует DataFrame, оставляя только строки с диапазоном яркости >= min_value.
    
    Args:
        df (pd.DataFrame): Входной DataFrame
        min_value (int): Минимальное значение диапазона
        channel (str): Канал для фильтрации ('r', 'g' или 'b')
        
    Returns:
        pd.DataFrame: Отфильтрованный DataFrame
    """
    column = f'range_{channel}'
    return df[df[column] >= min_value].reset_index(drop=True)



def plot_ranges(df: pd.DataFrame, save_path: Path) -> None:
    """
    Строит график диапазонов яркости по каналам R, G, B.
    
    Args:
        df (pd.DataFrame): DataFrame с данными (должен быть отсортирован)
        save_path (Path): Путь для сохранения графика
    """
    x = range(len(df))
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, df['range_r'], 'r-.', label='Red channel', linewidth=1)
    plt.plot(x, df['range_g'], 'g--', label='Green channel', linewidth=1)
    plt.plot(x, df['range_b'], 'b:', label='Blue channel', linewidth=1)
    
    plt.title('Brightness Range by Color Channels')
    plt.xlabel('Image Index (sorted by range_r)')
    plt.ylabel('Brightness Range (max - min)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=100)
    plt.show()



def main():
    """
    Основная функция программы.
    Выполняет последовательно все этапы обработки данных.
    """
    # 1. Загрузка и создание DataFrame
    df = load_annotation()
    print(f"Загружено {len(df)} изображений")
    
    # 2. Добавление колонок с диапазонами яркости
    df = add_brightness_ranges(df)
    print("Добавлены колонки range_r, range_g, range_b")
    
    # 3. Сортировка по зеленому каналу
    df_sorted = sort_df(df, 'range_r')
    print("Отсортировано по range_b")
    
    # 4. Фильтрация (если нужно - раскомментировать)
    # df_filtered = filter_df(df_sorted, min_value=220, channel='g')
    # df_final = df_filtered
    
    df_final = df_sorted
    
    # 5. Сохранение DataFrame
    output_dir = Path(__file__).parent / 'output'
    output_dir.mkdir(exist_ok=True)
    
    df_final.to_csv(output_dir / 'lab4_result.csv', index=False, encoding='utf-8')
    print(f"DataFrame сохранен: {output_dir / 'lab4_result.csv'}")
    
    # 6. Построение и сохранение графика
    plot_ranges(df_final, output_dir / 'brightness_ranges.png')
    print(f"График сохранен: {output_dir / 'brightness_ranges.png'}")


if __name__ == "__main__":
    main()

