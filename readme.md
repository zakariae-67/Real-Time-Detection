## 🎭 Face Recognition Attendance System

A real-time face recognition application built with **InsightFace** and **FAISS**, capable of detecting and recognizing faces through a webcam and automatically logging attendance (name + timestamp).

![Python](https://img.shields.io/badge/Python-3.9.13-blue)
![InsightFace](https://img.shields.io/badge/InsightFace-Face%20Recognition-orange)
![FAISS](https://img.shields.io/badge/FAISS-Similarity%20Search-informational)

---

## 📋 Introduction

Manually tracking attendance is slow, error-prone, and easy to bypass.

This project explores how real-time face recognition can automate the process: a webcam feed is analyzed frame by frame, faces are detected and compared against a database of known individuals, and a match is logged automatically with a name and a timestamp.

The system relies on InsightFace to generate high-quality facial embeddings and FAISS to perform fast similarity search against the known-faces database. Attendance is written to a CSV log, with built-in anti-duplicate logic so the same person isn't logged repeatedly within a short time window.

Logs are archived automatically every day, keeping a clean, dated history of attendance records.

## ✨ Features

- 🎥 Real-time face detection through the webcam (OpenCV)
- 🧠 Face recognition using facial embeddings (InsightFace) and fast similarity search (FAISS)
- 🗂️ Automatic generation of a known-faces database from a folder of images
- 📝 Attendance logging to CSV, with anti-duplicate protection (a name is only re-logged after a configurable time period)
- 🗄️ Automatic daily archiving of attendance logs
 
## 🏷️ Recognition Output
For each detected face, the system displays:

- The **predicted identity** (name of the matched person, or `"Unknown"`)
- The **similarity score** against the known-faces database
 
## 🛠️ Tech Stack

|Component	                |  Technology                  |
|---------------------------|------------------------------|
|Face Detection & Embeddings|	 InsightFace (`FaceAnalysis`)|
|Similarity Search	        |  FAISS                       |
|Data Persistence	          |  Pickle (`.pkl`) + CSV       |
|Language	                  |  Python 3.9.13               |

## 📂 Project Structure

```
.
├── main.py                      # Entry point: launches the webcam and detection loop
├── detector.py                  # Detect class: recognition and face logging
├── data_embedding.py            # Generates embeddings from known face images
├── requirements.txt             # Python dependencies
├── Images/                      # Known faces folder (one subfolder per person)
├── KnownFaces_Embeddings.pkl    # Generated embeddings (not versioned)
├── Detected_Faces.csv           # Current attendance log (not versioned)
├── .gitignore           
└── readme.md
```

# ⚙️ Prerequisites

- 🐍 Python 3.9.13
- 🎥 A working webcam
 
## 🚀 Installation

1. **Clone the repository**
```bash
   git clone https://github.com/zakariae-67/Real-Time-Detection.git
   cd Real-Time-Detection
   ```

2. **Create a virtual environment** (recommended)
```bash
   python -m venv .venv
   ```

Then **activate** it:
```bash
   source .venv/bin/activate   # Linux / Mac
   .venv\Scripts\activate      # Windows
   ```

Once activated, your terminal will show a `(.venv)` prefix, meaning that `pip`/`python` commands will run inside this isolated environment.

3. **Install dependencies**
```bash
   pip install -r requirements.txt
   ```

## 🧑‍🤝‍🧑 Preparing Known Faces

The `Images/` folder already exists at the root of the project (no need to create it). Simply add, **inside** `Images/`, one subfolder per person to recognize, each containing one or more photos of their face:
```
Images/
├── Alice/
│   ├── photo1.jpg
│   └── photo2.jpg
└── Bob/
    └── photo1.jpg
```
⚠️ Do not rename or delete the `Images/` folder itself — only add subfolders (one per person) inside it.

Then, generate the embeddings:
```bash
python data_embedding.py
```
✅ This creates the `KnownFaces_Embeddings.pkl` file containing the average embedding of each person, along with an empty `Detected_Faces.csv` file.

## ▶️ Usage
```bash
python main.py
```

- 🎥 A webcam window opens and displays detected faces along with their name (or `"Unknown"`) and similarity score.
- 📝 Each recognition is appended to `Detected_Faces.csv` (one entry per person per hour by default).
- 🗄️ The log is automatically archived every day to `~/Desktop/Attendance_Archives/`, then reset.
- ⌨️ Press `q` to quit cleanly (the current log is archived before closing).
 
## 📸 Attendance Archiving in Action

Every day, the current CSV log is automatically renamed with a timestamp and moved into `Desktop/Attendance_Archives/`, so previous attendance records are never overwritten:

![Attendance archives folder on Desktop](assets/Desktop_archives.png)

Example: multiple `Detected_Faces_*.xls` archive files, each timestamped, generated automatically as the application runs and is restarted.

## 🔧 Configuration

|Parameter	          |Location	                         | Description                                                                   |
|---------------------|----------------------------------|-------------------------------------------------------------------------------|
|`threshold`          |	`detector.py` → `recognize_face` | Similarity threshold to validate a recognition (default: `0.5`)               |
|`periode` (detector)	|`detector.py` → `__init__`	       | Minimum delay before re-logging the same person in the CSV (default: `3600` s)|
|`periode` (main)	    |`main.py`	                       | Log archiving frequency (default: `24h`)                                      |
|`det_size`	          |`FaceAnalysis.prepare`	           | InsightFace detection size (default: `640x640`)                               |

## ⚠️ Disclaimer
This project is intended for **educational and demonstration purposes only**.

## 📌 Notes

- 🙈 `*.pkl` and `Detected_Faces.csv` files are excluded from the repository via `.gitignore.
 
## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Moussaoui Zakariae**

[![GitHub](https://img.shields.io/badge/GitHub-zakariae--67-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/zakariae-67)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Zakariae%20Moussaoui-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/zakariae-moussaoui)
[![X](https://img.shields.io/badge/X-%40M__Dexter__1-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/M_Dexter_1)