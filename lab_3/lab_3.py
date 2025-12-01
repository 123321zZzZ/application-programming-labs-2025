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


