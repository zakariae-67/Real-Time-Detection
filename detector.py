from insightface.app import FaceAnalysis
import numpy as np
import faiss
import cv2 as cv
import csv
import time

class Detect:
    def __init__(self,data):
        self.app = FaceAnalysis(providers=["CPUExecutionProvider"])
        self.app.prepare(ctx_id=0, det_size=(640, 640))
        self.names = list(data.keys())
        self.embeddings = np.array([data[name] for name in self.names]).astype("float32")
        d = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(d)
        self.index.add(self.embeddings)
        self.last_log = {}
        self.periode = 3600

    def normalize(self,v):
        v = np.array(v)
        return v / np.linalg.norm(v)

    def recognize_face(self,query_embedding, index, names, threshold=0.5):
        query = self.normalize(query_embedding).astype('float32').reshape(1, -1)

        similarities, indices = index.search(query, k=1)

        best_score = similarities[0][0]
        best_index = indices[0][0]

        if best_score > threshold:
            return names[best_index], best_score
        else:
            return "Unknown", best_score

    def face_box(self,face,frame):
        box = face.bbox.astype(int)
        query = face.embedding

        name, best_score = self.recognize_face(query, self.index, self.names)

        cv.rectangle(frame, (box[0], box[1]), (box[2], box[3]), (0, 255, 0), 2)
        cv.putText(frame, f"{name} ({best_score:.2f})", (box[0], box[1] - 10), cv.FONT_HERSHEY_SIMPLEX, 0.7,
                   (0, 255, 0), 2)
        if name!="Unknown":
            now = time.time()
            if name not in self.last_log or now-self.last_log[name]>self.periode:
                with open("Detected_Faces.csv", mode="a", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow([name,time.strftime("%Y-%m-%d %H:%M:%S")])
                self.last_log[name]=now


    def detect(self, frame):
        faces=self.app.get(frame)

        for face in faces:
            self.face_box(face,frame)