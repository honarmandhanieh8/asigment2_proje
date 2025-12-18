import cv2
import numpy as np
import imageio

# ---------- تنظیمات ----------
width, height = 320, 240
num_frames = 60
gif_name = "tv_noise.gif"

frames = []

# ---------- ساخت فریم‌های نویز ----------
for _ in range(num_frames):
    # تولید نویز تصادفی
    noise = np.random.randint(
        0, 256, (height, width), dtype=np.uint8
    )

    # تبدیل به RGB برای GIF
    noise_rgb = cv2.cvtColor(noise, cv2.COLOR_GRAY2RGB)

    frames.append(noise_rgb)

# ---------- ذخیره GIF ----------
imageio.mimsave(gif_name, frames, fps=15)

print("TV Noise GIF ساخته شد ✅")
