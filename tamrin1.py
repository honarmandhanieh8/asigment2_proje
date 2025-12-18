import cv2
import numpy as np

img = cv2.imread("bat.jpg")   # مسیر تصویر خفاش
img = cv2.resize(img, (600, 300))

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray, (5, 5), 0)

_, thresh = cv2.threshold(blur, 0, 255,
                           cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

logo = np.zeros_like(thresh)

logo[thresh == 255] = 255

logo_bgr = cv2.cvtColor(logo, cv2.COLOR_GRAY2BGR)

cv2.putText(logo_bgr, "BATMAN",
            (200, 280),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.2, (255, 255, 255), 2)


cv2.imshow("Batman Logo", logo_bgr)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("batman_logo.png", logo_bgr)
