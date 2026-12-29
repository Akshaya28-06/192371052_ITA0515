import cv2
import matplotlib.pyplot as plt

# Read the image
image = cv2.imread(r"C:\Users\aksha\Downloads\pexels-am83-19542644.jpg")

if image is None:
    print("Error: Image not found!")
else:
    print("Image loaded successfully!")

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    plt.figure(figsize=(10,4))

    plt.subplot(1,2,1)
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(1,2,2)
    plt.imshow(gray_image, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.show()
