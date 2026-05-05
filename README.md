# VisionMark

VisionMark is a real-time face attendance system built with:

- `Flask` for the backend
- `HTML`, `CSS`, and `JavaScript` for the frontend
- `PostgreSQL` for data storage
- `OpenCV` with `LBPHFaceRecognizer` for face recognition

The system supports:

- user authentication
- student enrollment with richer profiles
- browser-based camera capture
- face model training
- session-based real-time attendance marking
- automatic `Present` / `Late` / `Absent` tracking
- attendance records and reports
- attendance session management by class and subject
- admin user management

## Project Structure

```text
face_attendance_system/
|-- app.py
|-- web_app.py
|-- database.py
|-- face_service.py
|-- config.py
|-- schema.sql
|-- setup_database.py
|-- requirements.txt
|-- templates/
|-- static/
|-- models/
`-- dataset/
```

## Requirements

- Python 3.10+
- PostgreSQL
- A webcam or phone camera exposed to the browser as a webcam

## Installation

1. Create and activate a virtual environment.

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

## Database Setup

1. Create the PostgreSQL database and tables using [schema.sql](schema.sql).

```sql
CREATE DATABASE attendance_system;
```

2. Update database values in `.env` or [config.py](config.py).

Example `.env`:

```env
DB_NAME=attendance_system
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5433
SECRET_KEY=change_this_secret
WEB_HOST=127.0.0.1
WEB_PORT=5000
TRAINING_IMAGES_COUNT=15
```

3. Run the setup script to create tables if needed and create/update the admin user.

```powershell
python setup_database.py
```

Default admin credentials:

- Username: `admin`
- Password: `admin123`

## Run the App

Start the web app with:

```powershell
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## How It Works

### 1. Login

- Admin, teacher, and student accounts can log in.
- Students can also sign up from the login page.

### 2. Student Enrollment

- Admin or teacher opens the Students page.
- The browser camera captures multiple face frames.
- The backend extracts valid face samples.
- Samples are saved in `dataset/<student_id>/`.
- The LBPH model is rebuilt and saved in `models/`.
- Student profiles can also store department, phone, guardian name, and guardian phone.

### 3. Attendance Sessions

- Admin or teacher opens the Take Attendance page.
- A class session is created with class, subject, teacher, date, and timings.
- The teacher selects the active session.
- The browser camera sends frames to the backend.
- The backend recognizes faces using the trained LBPH model.
- Attendance is marked once per student per session in PostgreSQL.
- If recognition happens after the configured late time, the student is marked `Late`.
- When a session is closed, remaining students in that class can be marked `Absent` automatically.

### 4. Records and Reports

- Filter attendance by date, student, class, session, and status
- Export attendance to CSV
- View daily, monthly, student-wise, class-wise, and session-wise reports

## Main Files

- [app.py](app.py): app launcher
- [web_app.py](web_app.py): Flask routes and web flow
- [database.py](database.py): PostgreSQL operations
- [face_service.py](face_service.py): face capture, training, and recognition service
- [config.py](config.py): environment and app configuration
- [schema.sql](schema.sql): SQL schema

## Notes

- Trained model files are stored in `models/`.
- Face sample images are stored in `dataset/`.
- Attendance uniqueness is enforced per `student_id + session` for session-based records.

## Troubleshooting

### Flask not found

Install dependencies again:

```powershell
pip install -r requirements.txt
```

### PostgreSQL connection error

Check:

- PostgreSQL is running
- Database name is correct
- Port is correct
- Username and password are correct

### Camera not working

Check:

- Browser camera permission is allowed
- No other app is locking the camera
- You are using a supported browser
- If using a phone, Windows/browser can see it as a webcam device

### No face recognized

Try:

- Better lighting
- Front-facing face position
- Re-enroll the student with clearer samples
- Ensure the model exists in `models/`

## License

This project is for educational and academic use unless you add your own license.
