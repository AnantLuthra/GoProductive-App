# Productivity Tracker

A web application for managing tasks and notes with privacy-focused design. Users can organize their work while administrators monitor system health through aggregate statistics.

## Features

### For Users
- Create, edit, and delete tasks with priorities and due dates
- Manage personal notes with titles and content
- Sort tasks by date, priority, or status
- Track task progress (Todo, In Progress, Done)
- All data is completely private to each user

### For Administrators
- View system-wide statistics (total users, tasks, notes)
- Monitor active users and platform engagement
- See task distribution by status and priority
- No access to individual user data (privacy-focused)

## Technology Stack

**Backend:** Flask, Flask-RESTful, Flask-Security, SQLAlchemy  
**Frontend:** Vue.js 3, Vue Router, Axios, Pinia  
**Database:** SQLite (can use PostgreSQL/MySQL)

## Quick Start

### Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python app.py
```
Backend runs on `http://localhost:5000`

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend runs on `http://localhost:5173`

## API Overview

### Authentication
All endpoints require token in header: `Authentication-Token: <token>`

### Main Endpoints

**Tasks:**
- `GET /api/task/details` - Get all tasks
- `POST /api/task/add` - Create task
- `PUT /api/task/update/<id>` - Update task
- `DELETE /api/task/delete?task_id=<id>` - Delete task

**Notes:**
- `GET /api/note/details` - Get all notes
- `POST /api/note/add` - Create note
- `PUT /api/note/update/<id>` - Update note
- `DELETE /api/note/delete?note_id=<id>` - Delete note

**Admin:**
- `GET /api/admin/UserSummary` - System statistics

## Database Schema

**Users:** id, email, password, fullname, qualification, dob  
**Tasks:** id, user_id, title, description, due_date, priority, status, created_at  
**Notes:** id, user_id, title, content, created_at  
**Roles:** id, name, description

## Security

- Password hashing with Flask-Security
- Token-based authentication
- User data isolation
- CORS protection
- SQL injection protection via ORM

## License

Open-source for educational purposes.

---

Made with care for better productivity management
