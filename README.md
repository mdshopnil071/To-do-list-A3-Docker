This project is a RESTful To-Do List CRUD API fully containerized using **Docker** and **Docker Compose**, with persistent data storage backed by **PostgreSQL**.

---

##  Architecture & Storage Swap

This project demonstrates clean layered backend architecture:
- **Routes & Services Unchanged**: The FastAPI endpoints, request validation (`models.py`), error handling, and response structures in `main.py` remain **100% identical** to earlier assignments.
- **Data Layer Swapped**: Only `repository.py` was replaced to switch from in-memory storage to PostgreSQL, loaded via the `DATABASE_URL` environment variable.

---

##  How to Run the Stack

1. **Set Up Environment File**:
   Copy `.env.example` to create your local `.env` file:
   ```bash
   cp .env.example .env

Start App + Database Together:
Run the full stack with a single command:
"docker compose up --build"

The API will be live and interactive at http://localhost:8000/docs

How Data Persistence Was Verified
Data persistence across container restarts was tested and proven using the following steps:

1. Created New Task: Sent a POST request to /tasks with the body {"title": "Persistence Test Task"} and received ID 4.

2. Verified Insertion: Sent a GET request to /tasks and confirmed the new item was present in the database.

3. Stopped and Removed Containers: Executed docker compose down to completely shut down and remove both the app and database containers.

4. Restarted Stack: Executed docker compose up -d to spin up a fresh set of containers.

5. Confirmed Data Survival: Sent a GET request to /tasks after the restart. Task ID 4 ("Persistence Test Task") was still intact because the PostgreSQL database files are saved in the persistent Docker volume (postgres_data mounted at /var/lib/postgresql/data).
