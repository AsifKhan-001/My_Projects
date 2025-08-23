import cv2
import numpy as np

# Canvas size
width, height = 600, 400
image = np.zeros((height, width, 3), dtype=np.uint8)

# Ball properties
x, y = 100, 100        # initial position
dx, dy = 4, 3          # velocity
radius = 30

while True:
    frame = image.copy()

    # Draw border rectangle
    cv2.rectangle(frame, (20, 20), (width-20, height-20), (0, 255, 0), thickness=3)

    # Change ball color randomly each frame
    color = np.random.randint(0, 255, size=3).tolist()

    # Draw ball
    cv2.circle(frame, (x, y), radius, color, -1)

    # Show frame
    cv2.imshow("Bouncing Ball Surprise", frame)

    # Update position
    x += dx
    y += dy

    # Bounce logic (reverse direction on border hit)
    if x - radius <= 20 or x + radius >= width-20:
        dx = -dx
    if y - radius <= 20 or y + radius >= height-20:
        dy = -dy

    # Exit on ESC key
    if cv2.waitKey(30) & 0xFF == 27:
        break

cv2.destroyAllWindows()