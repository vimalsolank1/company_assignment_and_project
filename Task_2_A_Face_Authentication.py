from fastapi import FastAPI, UploadFile, File
import face_recognition
import numpy as np
from PIL import Image
import io

#  create FastAPI app
app = FastAPI()
#home route to check API is running
@app.get("/")
def home():
    return {"message": "Face  Authentication API Running"}

# API for face verification
@app.post("/verify-face/")
async def verify_face(
    image1: UploadFile = File(...),
    image2: UploadFile = File(...)):

    # read first uploaded  image
    image1_in_bytes = await image1.read()

    # convert bytes into image format
    image1_PIL = Image.open(io.BytesIO(image1_in_bytes))

    #convert image into numpy array
    image1_array = np.array(image1_PIL)

    # read second uploaded image
    image2_in_bytes = await image2.read()

    #convert bytes into image format
    image2_PIL = Image.open(io.BytesIO(image2_in_bytes))
    #  convert image into numpy array
    image2_array = np.array(image2_PIL)

    #detect face locations in both images
    face_locations1 = face_recognition.face_locations(image1_array)
    face_locations2 = face_recognition.face_locations(image2_array)

    # check if face is detected or not
    if len(face_locations1) == 0 or len(face_locations2) == 0:
        return {"error": "Face  not detected in one or both images"}

    # generate face encoding for first image
    encoding1 = face_recognition.face_encodings(
        image1_array,
        face_locations1 )[0]

    # generate face encoding for second image
    encoding2 = face_recognition.face_encodings(
        image2_array,
        face_locations2)[0]
    # calculate distance between both face encodings
    distance = face_recognition.face_distance(
        [encoding1],
        encoding2 )[0]


    # check whether both faces belong to same person
    if distance < 0.6:
        result = "same person"
    else:
        result = "different person"

    # convert distance into similarity percentage
    similarity_score_in_percent = round((1 - distance) * 100, 2)
    # return final response
    return {
        "verification_result": result,
        "similarity_score": f"{similarity_score_in_percent}%",
        "face1_bounding_box": face_locations1,
        "face2_bounding_box": face_locations2
    }