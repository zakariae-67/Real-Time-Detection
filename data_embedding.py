from insightface.app import FaceAnalysis
from PIL import Image
import numpy as np
import pickle
import os
import cv2 as cv


class Data_embedding:
    def __init__(self):
        self.Images_path="Images"
        self.app=FaceAnalysis(providers=["CPUExecutionProvider"])
        self.app.prepare(ctx_id=0, det_size=(640,640))
        self.known_faces = {}

        #create the csv file
        open("Detected_Faces.csv", "w").close()

    #normalize the embedding
    def normalize(self,v):
        v = np.array(v)
        return v / np.linalg.norm(v)

    # create the embedding
    def get_embedding(self,img_path):
        img = Image.open(img_path).convert('RGB')
        img_array = np.array(img)
        img_bgr = cv.cvtColor(img_array, cv.COLOR_RGB2BGR)

        faces = self.app.get(img_bgr)
        if len(faces) == 0:
            return None
        return faces[0].embedding

    #create for each image its embedding
    def create_data(self):

        for folder_name in os.listdir(self.Images_path):
            embeddings = []
            for img in os.listdir(os.path.join(self.Images_path, folder_name)):
                full_path = os.path.join(self.Images_path, folder_name, img)
                emb = self.get_embedding(full_path)
                if emb is not None:
                    emb_normalized = self.normalize(emb)
                    embeddings.append(emb_normalized)

            embeddings = np.array(embeddings)
            mean_embedding = np.mean(embeddings, axis=0)
            self.known_faces[folder_name] = mean_embedding

    #save image and its embedding to the Detected_Faces.csv
    def save_data(self):
        with open("KnownFaces_Embeddings.pkl", "wb") as f:
            pickle.dump(self.known_faces, f)


# Create data
data_embd=Data_embedding()

data_embd.create_data()
data_embd.save_data()



















