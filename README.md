# 🏥 Hospital Management System

A simple **Hospital Management System** built using **Django** with **Function-Based Views (FBVs)**, **Templates**, and **REST APIs**. This project is developed **without using a database, models, or the Django admin panel**, making it ideal for learning Django routing, templates, and API development.

---

## 🚀 Features

- 👨‍⚕️ Doctor Module
- 🧑‍🤝‍🧑 Patient Module
- 📄 HTML Templates
- 🔗 Function-Based Views (FBVs)
- 🌐 REST APIs using `JsonResponse`
- 🔄 Dynamic URL Routing
- ❌ No Database
- ❌ No Models
- ❌ No Admin Panel

---

## 🛠️ Tech Stack

- Python
- Django
- HTML5

---

## 📂 Project Structure

```text
Hospital/
│── manage.py
│
├── Hospital/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── Doctor/
│   ├── templates/
│   │   ├── doctor.html
│   │   ├── doctor_details.html
│   │   ├── doctor_profile.html
│   │   └── doctor_contact.html
│   ├── urls.py
│   └── views.py
│
├── Patient/
│   ├── templates/
│   │   ├── patient.html
│   │   ├── patient_details.html
│   │   ├── patient_report.html
│   │   └── patient_bill.html
│   ├── urls.py
│   └── views.py
│
└── db.sqlite3
```

---
**Run Server**:
python manage.py runserver
## 📌 Doctor Module

### 🖥️ Template Pages

| Page | URL |
|------|-----|
| Doctor Home | `/doctor/` |
| Doctor Details | `/doctor/details/` |
| Doctor Profile | `/doctor/profile/` |
| Doctor Contact | `/doctor/contact/` |

### 🌐 REST APIs

| Method | Endpoint |
|---------|----------|
| GET | `/doctor/api/` |
| GET | `/doctor/api/details/` |
| POST | `/doctor/api/add/` |
| PUT | `/doctor/api/update/` |
| DELETE | `/doctor/api/delete/` |

### 🔄 Dynamic URLs

| URL | Output |
|-----|--------|
| `/doctor/101/` | Doctor ID : 101 |
| `/doctor/Ramesh/` | Doctor Name : Ramesh |

---

## 📌 Patient Module

### 🖥️ Template Pages

| Page | URL |
|------|-----|
| Patient Home | `/patient/` |
| Patient Details | `/patient/details/` |
| Medical Report | `/patient/report/` |
| Patient Bill | `/patient/bill/` |

### 🌐 REST APIs

| Method | Endpoint |
|---------|----------|
| GET | `/patient/api/` |
| GET | `/patient/api/details/` |
| POST | `/patient/api/add/` |
| PUT | `/patient/api/update/` |
| DELETE | `/patient/api/delete/` |

### 🔄 Dynamic URLs

| URL | Output |
|-----|--------|
| `/patient/201/` | Patient ID : 201 |
| `/patient/Rahul/` | Patient Name : Rahul |

---
**Test URLs:**
**Doctor Templates**
http://127.0.0.1:8000/doctor/
http://127.0.0.1:8000/doctor/details/
http://127.0.0.1:8000/doctor/profile/
http://127.0.0.1:8000/doctor/contact/
**Doctor APIs**
GET    /doctor/api/
GET    /doctor/api/details/
POST   /doctor/api/add/
PUT    /doctor/api/update/
DELETE /doctor/api/delete/
**Dynamic URLs**
http://127.0.0.1:8000/doctor/101/
http://127.0.0.1:8000/doctor/Ramesh/
**Patient Templates**
http://127.0.0.1:8000/patient/
http://127.0.0.1:8000/patient/details/
http://127.0.0.1:8000/patient/report/
http://127.0.0.1:8000/patient/bill/
**Patient APIs**
GET    /patient/api/
GET    /patient/api/details/
POST   /patient/api/add/
PUT    /patient/api/update/
DELETE /patient/api/delete/
**Dynamic URLs**
http://127.0.0.1:8000/patient/201/
http://127.0.0.1:8000/patient/Rahul/
