# Enter your code here
import cv2
import numpy as np

background = cv2.imread('bg.png')
background = cv2.resize(background, (640, 480))

cap = cv2.VideoCapture('greenscreen-asteroid.mp4')

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

roi_coordinates = []
selected_roi = False
average_color_hsv = None

def selected_patch(event, x, y, flags, param):
    global roi_coordinates, selected_roi, average_color_hsv, frame_to_process

    if event == cv2.EVENT_LBUTTONDOWN:
        pass

def get_average_color(frame, roi_coords):
    x,y,w,h = roi_coords
    if w > 0 and h > 0:
        patch = frame[y:y+h, x:x+w]

        # convert patch to HSV color
        patch_hsv = cv2.cvtColor(patch, cv2.COLOR_BGR2HSV)
        average_hsv = cv2.mean(patch_hsv, axis=(0,1))
        return average_hsv
    return None

def apply_chroma_keying(frame, lower_green, upper_green):
    # resize video frame to background image frame
    frame = cv2.resize(frame, (640, 480))

    # Adjust thresholds using Tolerance slider
    tol = cv2.getTrackbarPos("Tolerance", "Output of chroma keying:")
    lower = np.array([max(0, lower_green[0] - tol), lower_green[1], lower_green[2]])
    upper = np.array([min(180, upper_green[0] + tol), upper_green[1], upper_green[2]])

    # by default, images are read in BGR but for detection HSV is preferred, hence convert
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # create mask to detect green color
    mask = cv2.inRange(hsv, lower, upper)

    # Softness slider
    soft = cv2.getTrackbarPos("Softness", "Output of chroma keying:")
    if soft > 0:
        k = 2*soft + 1
        mask = cv2.GaussianBlur(mask, (k, k), 0)

    # invert mask to get the foreground
    mask_inv = cv2.bitwise_not(mask) 

    # extract the foreground from the frame using the inverted mask
    object = cv2.bitwise_and(frame, frame, mask=mask_inv)

    # extract the background from the background image using the mask
    bg = cv2.bitwise_and(background, background, mask=mask)

    # combine the foreground and background
    result = cv2.add(object, bg)

    return result
    #return object


ret, frame_to_process = cap.read()
if ret:
    print("Video paused. press c to continue with keying and q to exit")
    roi_coordinates = cv2.selectROI("Select ROI for green color", frame_to_process, fromCenter=False, showCrosshair=True)
    cv2.destroyWindow("Select ROI for green color")

    # get average color from patch
    if any(roi_coordinates):
        average_color_hsv = get_average_color(frame_to_process, roi_coordinates)
        if average_color_hsv is not None:
            lower_green = np.array([max(0, average_color_hsv[0] - 20), 50, 50])
            upper_green = np.array([min(180, average_color_hsv[0] + 20), 255, 255])
        else:
            lower_green = np.array([40, 50, 50])
            upper_green = np.array([80, 255, 255])
    else:
        lower_green = np.array([40, 50, 50])
        upper_green = np.array([80, 255, 255])

    cv2.namedWindow("Output of chroma keying:")
    cv2.createTrackbar("Tolerance", "Output of chroma keying:", 20, 60, lambda x: None)
    cv2.createTrackbar("Softness", "Output of chroma keying:", 0, 20, lambda x: None)

    while True:
        ret, frame = cap.read()
        if not ret:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        result = apply_chroma_keying(frame, lower_green, upper_green)
        cv2.imshow('Output of chroma keying:', result)

        key = cv2.waitKey(1) or 0xFF ==  ord('q')
        if key == ord('q') or key == 27:
            break

cap.release()
cv2.destroyAllWindows() 