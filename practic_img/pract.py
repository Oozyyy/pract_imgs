import os
import time
from multiprocessing import Pool
from PIL import Image, ImageDraw

SOURCE_DIR = "source_images"
OUTPUT_DIR = "processed"
NUM_IMAGES = 20
TARGET_SIZE = (800, 600)


def create_test_images():

    os.makedirs(SOURCE_DIR, exist_ok=True)
    for i in range(NUM_IMAGES):
        img = Image.new("RGB", (1600, 1200), color=(i * 10 % 255, 100, 150))
        draw = ImageDraw.Draw(img)
        draw.rectangle([200, 200, 1400, 1000], outline="white", width=10)
        img.save(os.path.join(SOURCE_DIR, f"img_{i}.jpg"))


def process_single_image(filename):

    source_path = os.path.join(SOURCE_DIR, filename)
    output_path = os.path.join(OUTPUT_DIR, f"out_{filename}")

    with Image.open(source_path) as img:
        img = img.transpose(Image.ROTATE_270)
        img = img.resize(TARGET_SIZE, Image.Resampling.LANCZOS)
        img = img.convert("L")
        img.save(output_path)


if __name__ == "__main__":
    create_test_images()
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    all_files = [f for f in os.listdir(SOURCE_DIR) if f.lower().endswith(".jpg")]

    print("Запуск последовательной обработки...")
    start_time = time.perf_counter()
    for file in all_files:
        process_single_image(file)
    sequential_time = time.perf_counter() - start_time
    print(f"Последовательная обработка завершена за: {sequential_time:.4f} сек.")

    print("Запуск параллельной обработки...")
    start_time = time.perf_counter()
    with Pool() as pool:
        pool.map(process_single_image, all_files)
    parallel_time = time.perf_counter() - start_time
    print(f"Параллельная обработка завершена за: {parallel_time:.4f} сек.")

    if parallel_time < sequential_time:
        print(
            f"Ускорение благодаря multiprocessing: в {sequential_time / parallel_time:.2f} раз(а)!"
        )
    else:
        print("Многопроцессорность не дала выигрыша.")