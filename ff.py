import struct

# 10 simple 7x5 mini-templates for digits 0-9 (scaled up 4x to fill a 28x28 grid)
templates = [
    ["11111", "10001", "10001", "10001", "10001", "10001", "11111"],  # 0
    ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],  # 1
    ["11111", "00001", "00001", "11111", "10000", "10000", "11111"],  # 2
    ["11111", "00001", "00001", "01111", "00001", "00001", "11111"],  # 3
    ["10001", "10001", "10001", "11111", "00001", "00001", "00001"],  # 4
    ["11111", "10000", "10000", "11111", "00001", "00001", "11111"],  # 5
    ["11111", "10000", "10000", "11111", "10001", "10001", "11111"],  # 6
    ["11111", "00001", "00001", "00010", "00100", "00100", "00100"],  # 7
    ["11111", "10001", "10001", "11111", "10001", "10001", "11111"],  # 8
    ["11111", "10001", "10001", "11111", "00001", "00001", "11111"],  # 9
]

with open("train-images-idx3-ubyte", "wb") as f:
    # 1. Write the 16-byte IDX header: magic=2051, count=10, rows=28, cols=28
    f.write(struct.pack(">IIII", 2051, 10, 28, 28))

    # 2. Write 10 images (784 bytes each)
    for digit in templates:
        pixels = bytearray()
        for row in range(28):
            for col in range(28):
                # Map 28x28 coordinate back to the 7x5 template (with a small margin)
                if 2 <= col < 22:
                    bit = digit[row // 4][(col - 2) // 4]
                    pixels.append(255 if bit == "1" else 0)
                else:
                    pixels.append(0)
        f.write(pixels)

print("Created 'train-images-idx3-ubyte' (7,856 bytes: 16-byte header + 10 images).")

with open(mnist_file, "rb") as f:
    f.seek(16)
    for _ in range(image_count):
        raw_pixels = list(f.read(784))
        image = []
        for i in range(28):
            row = raw_pixels[i * 28 : (i + 1) * 28]
            image.append(row)
            image_list.append(image)