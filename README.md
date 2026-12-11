# CampusFix AI

CampusFix AI is a smart campus issue management system for students, wardens, workers, secretaries, and admins.

It supports:

- Hostel complaints and official hostel requests
- Sports, gymkhana, ground, court, and equipment issues
- Lost and found reports with matching logic
- Mess, transport, network, safety, and general campus issues
- AI-style classification, routing, priority scoring, and duplicate detection
- Role-based dashboards
- Worker assignment
- Feedback and reports

---

## Tech Stack

### Backend

- Python
- Flask
- Flask SQLAlchemy
- Flask JWT Extended
- MySQL
- Pytest

### Frontend

- React
- Vite
- Axios
- React Router

### ML

- Python
- scikit-learn
- TF-IDF
- Rule-based fallback system

---

## User Roles

| Role | Main Work |
|---|---|
| Student | Submit complaints, lost/found items, feedback |
| Warden | Manage hostel complaints and assign workers |
| Worker | View assigned tasks and resolve them |
| Secretary | Handle sports, SWB/lost-found, and department issues |
| Super Admin | Manage users, hostels, departments, and reports |

---

## Demo Accounts (Development Only)

These accounts are created by the seed script for local development and testing.

| Role | Email | Password |
|------|-------|----------|
| Super Admin | `admin@campusfix.ai` | `Admin@123` |
| Warden | `warden@campusfix.ai` | `Warden@123` |
| Worker | `worker@campusfix.ai` | `Worker@123` |
| SWB Secretary | `secretary@campusfix.ai` | `Secretary@123` |
| Student | `student@campusfix.ai` | `Student@123` |

**To create these accounts**, run the seed script from the project root:

```bash
python -m backend.scripts.seed_demo_users
```

Or from the `backend/` directory:

```bash
python scripts/seed_demo_users.py
```

> ⚠️ **Security Note**: These are development-only credentials with weak passwords. Never use them in production.

---

## Project Structure

```txt
campusfix-ai/
├── backend/
├── frontend/
├── ml/
├── docs/
├── scripts/
├── docker-compose.yml
├── README.md
├── LICENSE
├── .gitignore
├── .dockerignore
└── .env.example