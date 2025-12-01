import cv2
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import argparse
from typing import Tuple


def load_image(image_path: Path) -> np.ndarray:
    """
    Загружает (преобразует в масив чисел) изображение с диска с помощью OpenCV.

    Args:
        image_path (Path): Абсолютный или относительный путь к изображению.

    Returns:
        np.ndarray: Массив пикселей в формате BGR.

    Raises:
        FileNotFoundError: Если файл не существует.
        ValueError: Если OpenCV не смог загрузить изображение.
    """
    if not image_path.exists():
        raise FileNotFoundError(f"Файл изображения не найден: {image_path}")

    img = cv2.imread(str(image_path))
    if img is None:
        raise ValueError(f"Не удалось загрузить изображение (неподдерживаемый формат или повреждён): {image_path}")

    return img


def add_gaussian_noise(image: np.ndarray, loc: float = 0.0, scale: float = 100.0) -> np.ndarray:
    """
    Накладывает аддитивный гауссовский белый шум на изображение.

    Args:
        image (np.ndarray): Входное изображение (BGR, тип uint8).
        loc (float): Среднее значение шума. По умолчанию 0.0.
        scale (float): Стандартное отклонение шума. По умолчанию 25.0.

    Returns:
        np.ndarray: Зашумлённое изображение (BGR, тип uint8).

    Note:
        Шум генерируется отдельно для каждого канала каждого пикселя.
        Результат обрезается до диапазона [0, 255].
    """
    # Генерация шума той же формы, что и изображение
    noise = np.random.normal(loc=loc, scale=scale, size=image.shape).astype(np.float32)
    
    # Наложение шума с промежуточным преобразованием в float32
    noisy = image.astype(np.float32) + noise
    
    # Ограничение значений и возврат к uint8
    noisy = np.clip(noisy, 0, 255).astype(np.uint8)
    
    return noisy


def save_image(image: np.ndarray, output_path: Path) -> None:
    """
    Сохраняет изображение в файл.

    Args:
        image (np.ndarray): Изображение в формате BGR (uint8).
        output_path (Path): Путь для сохранения (включая имя файла).

    Raises:
        RuntimeError: Если OpenCV не смог записать файл.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    success = cv2.imwrite(str(output_path), image)
    if not success:
        raise RuntimeError(f"Не удалось сохранить изображение: {output_path}")


def show_image(image: np.ndarray) -> None:
    """
    Отображает изображение с помощью matplotlib (в RGB).

    Args:
        image (np.ndarray): Входное изображение в формате BGR.
    """
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    plt.imshow(rgb_image)  
    plt.axis('off')
    plt.show()


def parse_arguments() -> argparse.Namespace:
    """
    Парсит аргументы командной строки.

    Returns:
        argparse.Namespace: Объект с аргументами.
    """
    parser = argparse.ArgumentParser(description="Добавление белого шума к изображению")

    parser.add_argument('input_image',type=Path,
        help='Путь к входному изображению (относительный или абсолютный)'
    )
    parser.add_argument('output_image',type=Path,
        help='Путь для сохранения зашумлённого изображения'
    )
    parser.add_argument('--loc',type=float,default=0.0,
        help='Среднее значение гауссовского шума (по умолчанию: 0.0)'
    )
    parser.add_argument('--scale',type=float,default=100.0,
        help='Стандартное отклонение шума (по умолчанию: 100.0)'
    )
    return parser.parse_args()


def main() -> None:
    """
    Основная функция программы: 
    - парсит аргументы,
    - загружает изображение,
    - добавляет шум,
    - сохраняет и отображает результат.
    """
    args = parse_arguments()

    # Преобразуем пути в абсолютные (относительно текущей рабочей директории)
    input_path = args.input_image.resolve()
    output_path = args.output_image.resolve()

    print(f"\nЗагрузка изображения: {input_path}")
    image = load_image(input_path)

    print(f"\nДобавление шума (loc={args.loc}, scale={args.scale})...")
    noisy_image = add_gaussian_noise(image, loc=args.loc, scale=args.scale)

    print(f"\nСохранение результата: {output_path}")
    save_image(noisy_image, output_path)

    print("\nОтображение изображения...")
    show_image(noisy_image)


if __name__ == "__main__":
    main()