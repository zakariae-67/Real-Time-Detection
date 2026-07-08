from detector import Detect
import pickle
import cv2 as cv
import time
import os
import shutil

#Specify where to store the detection archives
desktop=os.path.join(os.path.expanduser("~"),"Desktop")
ARCHIVE_FOLDER=os.path.join(desktop,"Attendance_Archives")
os.makedirs(ARCHIVE_FOLDER, exist_ok=True)



#Load data
with open("KnownFaces_Embeddings.pkl","rb") as f:
    data=pickle.load(f)


# Create an object of the Detect class
Det=Detect(data)

#Parameters
start=time.time()
periode=24*60*60


cap=cv.VideoCapture(0)
cap.set(3,1200)
cap.set(4,600)

while True:
    sucess, frame=cap.read()
    if not sucess:
       break

    Det.detect(frame)
    cv.imshow("face",frame)

    # Save the day's detection file
    if time.time()-start>periode:

        timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
        dst = os.path.join(ARCHIVE_FOLDER,f"Detected_Faces_{timestamp}.csv")

        shutil.copy("Detected_Faces.csv", dst)
        open("Detected_Faces.csv", "w").close()
        Det.last_log.clear()
        start=time.time()

    if cv.waitKey(1) & 0xFF==ord('q'):
        timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
        dst = os.path.join(ARCHIVE_FOLDER, f"Detected_Faces_{timestamp}.csv")

        # Save the detection file during the working periodq
        shutil.copy("Detected_Faces.csv", dst)
        open("Detected_Faces.csv", "w").close()
        Det.last_log.clear()
        break

cap.release()
cv.destroyAllWindows()







