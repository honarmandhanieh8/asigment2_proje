import cv2
import numpy as np
import imageio

image_path = "landscape.jpg"   
gif_name = "snowfall.gif"
num_frames = 60                
num_snowflakes = 300
height, width = 0, 0

img = cv2.imread(image_path)
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
height, width, _ = img.shape

snowflakes = np.zeros((num_snowflakes, 2), dtype=np.float32)
snowflakes[:, 0] = np.random.randint(0, width, num_snowflakes)
snowflakes[:, 1] = np.random.randint(0, height, num_snowflakes)

frames = []

for _ in range(num_frames):
    frame = img.copy()

    for flake in snowflakes:
        x, y = int(flake[0]), int(flake[1])
        cv2.circle(frame, (x, y), 2, (255, 255, 255), -1)

        flake[1] += np.random.uniform(1, 3)
        flake[0] += np.random.uniform(-0.5, 0.5)

        if flake[1] > height:
            flake[1] = 0
            flake[0] = np.random.randint(0, width)

    frames.append(frame)

imageio.mimsave(gif_name, frames, fps=12)

print("GIF snowfall ساخته شد ✅")
