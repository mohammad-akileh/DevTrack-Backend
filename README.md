# 🚀 DevTrack API

A robust Task Management REST API built with **FastAPI**, **PostgreSQL**, and **Docker**.
This project demonstrates modern backend practices including JWT Authentication, Containerization, and Relational Database design.

## 🛠️ Tech Stack
* **Framework:** FastAPI (Python 3.12)
* **Database:** PostgreSQL 15
* **ORM:** SQLModel (SQLAlchemy + Pydantic)
* **Infrastructure:** Docker & Docker Compose
* **Authentication:** JWT (JSON Web Tokens) with Bcrypt hashing

## ✨ Key Features
* **Secure Auth:** User registration and login with hashed passwords.
* **Project Management:** Users can create private projects (Role-Based Access).
* **Data Integrity:** Foreign keys ensure tasks are correctly linked to projects and users.
* **Dockerized:** Fully isolated environment running on Linux containers.

## 🏃‍♂️ How to Run

1.  **Clone the repo:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/DevTrack.git](https://github.com/YOUR_USERNAME/DevTrack.git)
    cd DevTrack
    ```

2.  **Start the Server (Docker):**
    ```bash
    docker compose up -d
    ```

3.  **Access the API:**
    * Open `http://localhost:8000/scalar` for interactive documentation.
