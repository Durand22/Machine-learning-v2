import csv
import os

folder = os.path.dirname(os.path.abspath(__file__))
mnist_file = os.path.join(folder, "train-images-idx3-ubyte")
label_file = os.path.join(folder, "train-labels-idx1-ubyte")
image_count = 10
image_list = []

# Ask how many images to process (press Enter for 10)
answer = input("Enter the number of images to process (default 10): ")
image_count = int(answer) if answer else 10

# --- PART 1A: Load & normalize 10 images into image_list ---
with open(mnist_file, "rb") as f:
    f.seek(16)
    for _ in range(image_count):
        raw_pixels = list(f.read(784))
        for r in range(784):
            raw_pixels[r] = round(raw_pixels[r] / 255, 2)
        image_list.append(raw_pixels)

# --- PART 1B: Load 10 matching labels into image_labels ---
with open(label_file, "rb") as f:
    f.seek(8)
    image_labels = list(f.read(image_count))  # Reads all 10 labels at once: e.g. [5, 0, 4, ...]

# --- PART 2: Reshape flat 784 list into 28x28 grid ---
def Generate_Image(image_index):
    pixels = image_list[image_index]
    Image = []
    for row in range(28):
        row_pixels = pixels[row * 28 : (row + 1) * 28]
        Image.append(row_pixels)
    return Image

# --- PART 3: Export to CSV with switching option ---
def Generate_csv(image_count, mode="grid", filename="output.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)

        if mode == "grid":
            # Stacks each 28x28 image followed by its label row and a blank separator
            for i in range(image_count):
                writer.writerow([])
                writer.writerow([f"Label: {image_labels[i]}"])
                writer.writerow([])
                writer.writerows(Generate_Image(i))


        elif mode == "flat":
            # Writes 1 image per row: [label, px_0, px_1, ..., px_783]
            for i in range(image_count):
                writer.writerow([image_labels[i]] + image_list[i])

        else:
            print("Invalid mode. Choose 'grid' or 'flat'.")
