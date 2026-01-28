# Enter your code here
import cv2
import numpy as np

image = cv2.imread('blemish.png')
clone = image.copy()
window_name = 'Blemish Removal'

r = 15
search_r = 40

def find_clean_patch(image, x, y, r, search_r):
    h, w = image.shape[:2]
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    best_center = (x, y)
    best_var = float('inf')

    x1 = max(r, x - search_r)
    x2 = min(w - r, x + search_r)
    y1 = max(r, y - search_r)
    y2 = min(h - r, y + search_r)

    for dy in range(y1, y2):
        for dx in range(x1, x2):
            patch = gray[dy - r:dy + r, dx - r:dx + r]
            if patch.size == 0:
                continue

            variance = np.var(patch)
            if variance < best_var:
                best_var = variance
                best_center = (dx, dy)

    return best_center

def on_mouse(event, x, y, flags, param):
    global image, clone

    if event == cv2.EVENT_LBUTTONDOWN:
        h, w = image.shape[:2]
        center = (x, y)

        # blemish mask
        mask = np.zeros((h, w), np.uint8)
        cv2.circle(mask, center, r, 255, -1)

        # define patch source coordinates
        src_center = find_clean_patch(image, x, y, r, search_r)
        src_x, src_y = src_center

        # bounding box
        y1 = max(y - r, 0)
        y2 = min(y + r, h)
        x1 = max(x - r, 0)
        x2 = min(x + r, w)
        src_y1 = max(src_y - r, 0)
        src_y2 = min(src_y + r, h)

        # extract patch and mask
        src_patch = clone[src_y1:src_y2, x1:x2]
        dst_patch = image[y1:y2, x1:x2]
        mask_patch = mask[y1:y2, x1:x2]

        # place the patch on the clone image using seamlessClone
        result = cv2.seamlessClone(src_patch, dst_patch, mask_patch, (r,r), cv2.NORMAL_CLONE)

        # Replace the modified patch back to the original image
        image[y1:y2, x1:x2] = result

cv2.namedWindow(window_name)
cv2.setMouseCallback(window_name, on_mouse)

while True:
    cv2.imshow(window_name, image)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC key to exit
        break