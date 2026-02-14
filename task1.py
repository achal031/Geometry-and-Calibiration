import cv2
import numpy as np



image_path = r"image.png"
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found. Check file name and extension.")
    exit()

display_image = image.copy()
print("Image loaded successfully!")



pixel_pts = np.array([
    [100, 150],
    [400, 150],
    [100, 400],
    [400, 400]
], dtype=np.float32)


robot_pts = np.array([
    [0, 0],
    [200, 0],
    [0, 200],
    [200, 200]
], dtype=np.float32)


for pt in pixel_pts:
    cv2.circle(display_image, (int(pt[0]), int(pt[1])), 5, (0,0,255), -1)


H, status = cv2.findHomography(pixel_pts, robot_pts)
print("Homography Matrix:\n", H)



def pixel_to_robot(u, v, H):
    pixel = np.array([u, v, 1])
    robot = H @ pixel
    robot = robot / robot[2]  # normalize
    return robot[0], robot[1]



def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        X_robot, Y_robot = pixel_to_robot(x, y, H)

        
        cv2.circle(display_image, (x, y), 6, (0,255,0), -1)

        
        text = f"({X_robot:.1f}, {Y_robot:.1f}) mm"
        cv2.putText(display_image, text, (x+10, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (255,0,0), 1)

        print(f"Pixel ({x},{y}) -> Robot ({X_robot:.2f}, {Y_robot:.2f}) mm")




cv2.imshow("Calibration Image", display_image)
cv2.setMouseCallback("Calibration Image", mouse_callback)

cv2.waitKey(0)
cv2.destroyAllWindows()
