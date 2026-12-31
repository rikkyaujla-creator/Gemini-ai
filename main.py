import cv2
import numpy as np

width, height = 1920, 1080
img = np.zeros((height, width, 3), dtype=np.uint8)

cv2.putText(img, '2027', (300, 580), cv2.FONT_HERSHEY_SIMPLEX, 5, (255, 255, 255), 5)

out = cv2.VideoWriter('output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30, (width, height))
out.write(img)
out.release()
