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


