from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from database import get_connection, init_db
from models import LoginRequest, RegisterRequest


app = FastAPI(title="Deliberately Vulnerable FastAPI App")

# Intentionally open CORS policy for easier testing from tools/browsers.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


@app.on_event("startup")
def startup() -> None:
    init_db()


app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
def serve_index():
    return FileResponse(str(FRONTEND_DIR / "index.html"))


@app.get("/login")
def serve_login():
    return FileResponse(str(FRONTEND_DIR / "login.html"))


@app.post("/api/register")
def register(data: RegisterRequest):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO users (username, email, password, role, secret_note) VALUES (?, ?, ?, 'user', ?)",
            (data.username, data.email, data.password, f"Private note for {data.username}"),
        )
        conn.commit()
    except Exception as exc:
        conn.close()
        raise HTTPException(status_code=400, detail=f"Registration failed: {exc}") from exc

    user_id = cur.lastrowid
    conn.close()
    return {"message": "registered", "user_id": user_id}


@app.post("/api/login")
def login(data: LoginRequest):
    conn = get_connection()
    cur = conn.cursor()

    # Vulnerability: SQL Injection (direct string interpolation with user input).
    query = f"SELECT id, username, email FROM users WHERE username = '{data.username}' AND password = '{data.password}'"
    row = cur.execute(query).fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"message": "login ok", "user": dict(row)}
