# Restaurant Live Table Order & Billing System

## 📌 Overview

This project is a **Restaurant Live Table Order & Billing System** built using **Django and Django REST Framework**.
It tracks **table occupancy**, **menu orders**, and **billing status** in real time with secure, role-based access.

This system is designed as an **API-first backend**, suitable for integration with any frontend (Web / Mobile / POS).

---

## 🚀 Features

### ✅ Table Management

* Create and manage restaurant tables
* Track table status:

  * **AVAILABLE**
  * **OCCUPIED**
  * **BILL REQUESTED**
  * **CLOSED**
* Table status automatically updates when orders and billing occur

---

### ✅ Menu & Orders

* Manage menu items (Starter / Main / Drink / Dessert)
* Create orders with **multiple items per table**
* Track order lifecycle
* Orders are linked directly to tables

---

### ✅ Billing

* Generate bill per table
* Calculate **total amount + tax (5%)**
* Mark bill as **PAID**
* Automatically reset table status to **AVAILABLE** after payment

---

### ✅ Automation / Background Logic

* **Django Signals** automatically mark tables as `OCCUPIED` when an order is created
* Ensures real-time table state updates without manual intervention

---

### ✅ Security & Authentication

* All APIs are protected using **IsAuthenticated**
* Session-based authentication via Django Admin
* Ready for role-based access (Waiter / Cashier / Manager)

---

## 🛠 Tech Stack

* Python 3.x
* Django 5.x
* Django REST Framework
* SQLite (default DB)
* Django Admin (for authentication & management)

---

## ⚙️ Setup Instructions

```bash
# Clone the repository
git clone <YOUR_GITHUB_REPO_URL>
cd restaurant_system

# Create virtual environment
python -m venv venv

# Activate venv (Windows)
venv\Scripts\activate

# Install dependencies
pip install django djangorestframework

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start server
python manage.py runserver
```

---

## 🔐 Login Details (Local)

* Admin URL: `http://127.0.0.1:8000/admin/`
* Use the superuser credentials created above

---

## 📡 API Endpoints

### Tables

* `GET /api/tables/`
* `POST /api/tables/`

### Menu

* `GET /api/menu/`
* `POST /api/menu/`

### Orders

* `GET /api/orders/`
* `POST /api/orders/`

### Billing

* `POST /api/billing/generate/<table_id>/`
* `POST /api/billing/paid/<bill_id>/`

---

## 🧪 Sample Order Payload

```json
{
  "table": 1,
  "items": [
    { "menu_item": 1, "quantity": 2 }
  ]
}
```

---

## 📌 Assumptions & Notes

* Flat 5% tax applied
* One active bill per table
* HTML forms do not support nested lists; orders are created via JSON
* Designed as backend-only (API-first)

---

## ✅ Assignment Coverage Checklist

✔ Table Management
✔ Menu & Orders
✔ Billing Workflow
✔ Authentication
✔ Automation / Background Logic
✔ Clean REST Architecture

---

## 👨‍💻 Author

Pradeep
Full Stack / Backend Developer
