# task4_image_processor.py
from PIL import Image, ImageFilter, ImageEnhance
import os

file = input("Image file name ivvu (ex: photo.jpg): ")
img = Image.open(file)
print(f"Original Size: {img.size}")

while True:
    print("\n1. Resize  2. Grayscale  3. Blur  4. Brightness  5. Rotate  6. Save & Exit")
    choice = input("Choice: ")

    if choice == "1":
        w = int(input("New Width: "))
        h = int(input("New Height: "))
        img = img.resize((w, h))
        print("Resized!")

    elif choice == "2":
        img = img.convert("L")
        print("Grayscale Done!")

    elif choice == "3":
        img = img.filter(ImageFilter.BLUR)
        print("Blur Done!")

    elif choice == "4":
        factor = float(input("Brightness (1.0 = normal, 1.5 = bright): "))
        img = ImageEnhance.Brightness(img).enhance(factor)
        print("Brightness Done!")

    elif choice == "5":
        angle = int(input("Angle: "))
        img = img.rotate(angle)
        print("Rotated!")

    elif choice == "6":
        img.save("output_" + os.path.basename(file))
        print("Saved as output_" + file)
        break

img.show()
