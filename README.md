# Globussoft Assignment

This repository contains solutions for both tasks given in the Globussoft assignment.

**Name:** Vimal Solanki

**Email:** [vimal162002@gmail.com](mailto:vimal162002@gmail.com)

## Task 1: Amazon Laptop Data Scraper

This script scrapes laptop product data from Amazon India and stores the data in a CSV file with timestamp.

### Extracted Details

* Product Title
* Price
* Rating
* Product Image URL
* Ad / Organic Result

### Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas

### Run the Script

```bash
python Task_1_amazon_scraper.py
```

---

## Task 2: Face Authentication API

This project is a Face Verification API built using FastAPI and face_recognition library.

The API:

* Accepts two face images
* Detects faces
* Generates face embeddings
* Compares similarity between faces
* Returns verification result and similarity score

### Technologies Used

* Python
* FastAPI
* face_recognition
* NumPy
* Pillow

## Face Authentication Flow Diagram

```text
User Uploads Two Images
            │
            ▼
     FastAPI Receives Images
            │
            ▼
 Convert Images into NumPy Arrays
            │
            ▼
      Detect Face Locations
            │
            ▼
      Generate Face Encodings
            │
            ▼
 Compare Face Similarity Distance
            │
            ▼
 Check Threshold (0.6)
      │               │
      ▼               ▼
 Same Person    Different Person
            │
            ▼
 Return JSON Response
 - Verification Result
 - Similarity Score
 - Bounding Boxes
```



### Run the API

```bash
python -m uvicorn Task_2_A_Face_Authentication:app --reload
```

### Open API Documentation

```text
http://127.0.0.1:8000/docs
```

### API Output

* Verification Result
* Similarity Score
* Face Bounding Boxes

---

## Project Structure

```text
Globussoft_Assignment/
│
├── Task_1_amazon_scraper.py
├── Task_2_A_Face_Authentication.py
├── requirements.txt
├── README.md
└── sample_images/
```

---

## Sample Images

Sample images are added inside the `sample_images` folder for testing the API.
