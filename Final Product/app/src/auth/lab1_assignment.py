# Modified from 3_readVideo.py for Lab1 Assignment
import numpy as np
import cv2

# Replace with your actual student ID and name
STUDENT_ID = "114502902"
NAME = "NG QI CHENG"

def save_color_channel(frame, channel):
    """Save frame with only specific color channel visible"""
    # Create a copy of the frame
    color_frame = frame.copy()
    
    if channel == 'r':  # Red channel only
        color_frame[:, :, 0] = 0  # Set blue channel to 0
        color_frame[:, :, 1] = 0  # Set green channel to 0
        filename = f"{STUDENT_ID}_{NAME}_Capture_r.png"
    elif channel == 'g':  # Green channel only
        color_frame[:, :, 0] = 0  # Set blue channel to 0
        color_frame[:, :, 2] = 0  # Set red channel to 0
        filename = f"{STUDENT_ID}_{NAME}_Capture_g.png"
    elif channel == 'b':  # Blue channel only
        color_frame[:, :, 1] = 0  # Set green channel to 0
        color_frame[:, :, 2] = 0  # Set red channel to 0
        filename = f"{STUDENT_ID}_{NAME}_Capture_b.png"
    
    # Save the image
    cv2.imwrite(filename, color_frame)
    print(f"Saved {filename}")

### Capture from camera or Read a video ###
cap = cv2.VideoCapture('minion_video.avi')  # Use your video filename

# Create window name with student ID and name
window_name = f"{STUDENT_ID}_{NAME}_Video"

print("Controls:")
print("Press 'r' to save current frame as red image")
print("Press 'g' to save current frame as green image") 
print("Press 'b' to save current frame as blue image")
print("Press 'q' to quit")

### Display the frame ###
while(cap.isOpened()):
    ret, frame = cap.read()
    
    if not ret:
        break
        
    ### Do the processing (convert RGB to grayscale) ###
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cv2.imshow(window_name, gray)
    
    # Check for key presses
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('r'):
        save_color_channel(frame, 'r')
    elif key == ord('g'):
        save_color_channel(frame, 'g')
    elif key == ord('b'):
        save_color_channel(frame, 'b')
    elif key == ord('q'):
        break

### Close and Exit ###
cap.release()
cv2.destroyAllWindows()