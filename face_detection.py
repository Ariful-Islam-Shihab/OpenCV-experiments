import os
import cv2
import sys
from zipfile import ZipFile
from urllib.request import urlretrieve

def download_and_unzip(url, save_path):
    print(f"Downloading and extracting assests....", end="")

    # Downloading zip file using urllib package.
    urlretrieve(url, save_path)

    try:
        # Extracting zip file using the zipfile package.
        with ZipFile(save_path) as z:
            # Extract ZIP file contents in the same directory.
            z.extractall(os.path.split(save_path)[0])

        print("Done")

    except Exception as e:
        print("\nInvalid file.", e)


URL = r"https://www.dropbox.com/s/efitgt363ada95a/opencv_bootcamp_assets_12.zip?dl=1"

asset_zip_path = os.path.join(os.getcwd(), f"opencv_bootcamp_assets_12.zip")

# Download if assest ZIP does not exists.
if not os.path.exists(asset_zip_path):
    download_and_unzip(URL, asset_zip_path)
# ====================================================================

s = 0
if len(sys.argv)>1:
    s = sys.argv[1]

source = cv2.VideoCapture(s)
cv2.namedWindow('Face Detection',cv2.WINDOW_NORMAL)

net = cv2.dnn.readNetFromCaffe("deploy.prototxt", "res10_300x300_ssd_iter_140000_fp16.caffemodel")

in_width = 300
in_height = 300
mean = [104,117,123]
scale_factor = 1
conf_threshold = 0.75

while cv2.waitKey(1) !=27:
    ret, frame = source.read()
    if not ret:
        break
    
    frame = cv2.flip(frame,1)
    frmae_height,frame_width = frame.shape[:2]
    blob = cv2.dnn.blobFromImage(frame,scale_factor,(in_width,in_height),mean,swapRB=False,crop=False)

    # cv2.rectangle(frame,(x_))
    net.setInput(blob)
    detections = net.forward()
    
    for i in range(detections.shape[2]):
        confidence = detections[0,0,i,2]
        if confidence<conf_threshold:
            continue
        x_top_left = int(detections[0,0,i,3]*frame_width)
        y_top_left = int(detections[0,0,i,4]*frmae_height)

        x_bottom_right = int(detections[0,0,i,5]*frame_width)
        y_bottom_right = int(detections[0,0,i,6]*frmae_height)

        
        label =f'Confidence: {confidence:.2f}'
        label_size, base_line = cv2.getTextSize(label,cv2.FONT_HERSHEY_SIMPLEX,0.5,1)

        cv2.rectangle(
                frame,
                (x_top_left, y_top_left - label_size[1]),
                (x_top_left + label_size[0], y_top_left + base_line),
                (255, 255, 255),
                cv2.FILLED,
            )
        cv2.putText(frame, label, (x_top_left, y_top_left), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0))
    
    t,_ = net.getPerfProfile()
    label = f'Inference time: {t*1000.0/cv2.getTickFrequency()}'
    cv2.putText(frame,label,(0,15),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0))
    cv2.imshow('Face Detection',frame)

source.release()
cv2.destroyWindow('Face Detection')