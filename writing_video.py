import os
import cv2
import sys
import matplotlib.pyplot as plt
source = 0
if len(sys.argv)>1:
    source = sys.argv[1]

cap = cv2.VideoCapture(source)
if not cap.isOpened():
    print('Error opening video stream or file')
    sys.exit()

ret, frame = cap.read()
plt.imshow(frame[:,:,::-1])
plt.show()

frame_width = int(cap.get(3))
frame_height = int(cap.get(4))

out_avi = cv2.VideoWriter('output.avi',cv2.VideoWriter_fourcc('M','J','P','G'),10,(frame_width,frame_height))
out_mp4 = cv2.VideoWriter('output.mp4',cv2.VideoWriter_fourcc(*'mp4v'),10,(frame_width,frame_height))

while cap.isOpened():
    ret, frame = cap.read()

    if not ret:
        break

    out_avi.write(frame)
    out_mp4.write(frame)

    cv2.imshow('Frame',frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out_avi.release()
out_mp4.release()

cv2.destroyAllWindows()

# Preview the saved video using OpenCV.
playback = cv2.VideoCapture('output.mp4')
if not playback.isOpened():
    print('Could not open output.mp4 for playback')
    sys.exit()

while True:
    ret, frame = playback.read()
    if not ret:
        break
    cv2.imshow('Saved Video (press q to quit)', frame)
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

playback.release()
cv2.destroyAllWindows()
