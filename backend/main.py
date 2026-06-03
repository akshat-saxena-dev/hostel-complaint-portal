from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import Complaint, UserLogin, UserRegister
from db import get_connection

import bcrypt

SECRET_KEY = "my-super-secret-key"
ALGORITHM = "HS256"

from jose import jwt

def create_access_token(data: dict):

    token = jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def verify_token(token: str):

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return payload



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/me")
async def get_current_user(
    authorization: str = Header()
):
    token = authorization.replace(
        "Bearer ",
        ""
    )
    
    try:
        payload = verify_token(token)

    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
    
    return payload


@app.get("/complaints")
async def get_complaints():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM complaints
    """)

    complaints = cursor.fetchall()

    result = []

    for complaint in complaints:

        result.append({
            "id": complaint[0],
            "title": complaint[1],
            "description": complaint[2],
            "room": complaint[3],
            "student": complaint[4],
            "resolved": bool(complaint[5])
        })

    conn.close()

    return result


@app.post("/complaints")
async def create_complaint(
    complaint: Complaint,
    authorization: str = Header()
    ):

    token = authorization.replace(
        "Bearer ",
        ""
    )

    payload = verify_token(token)

    username = payload["username"]

    role = payload["role"]

    conn = get_connection()
    cursor = conn.cursor()

    if role != "student":
        conn.close()
        raise HTTPException(
            status_code=403,
            detail="Only students can create complaints"
        )
    
    cursor.execute("""
    INSERT INTO complaints
    (title, description, room, student, resolved)
    VALUES (?, ?, ?, ?, ?)
    """, (
        complaint.title,
        complaint.description,
        complaint.room,
        username,
        0
    ))

    conn.commit()
    conn.close()

    return {
        "message": "Complaint created successfully",
    }


@app.post("/register")
async def create_new_user(user: UserRegister):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM users
        WHERE username = ?
    """, (
        user.username,
    ))

    existing_user = cursor.fetchone()

    if existing_user is not None:
        conn.close()
        
        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )
    
    hashed_password = bcrypt.hashpw(
        user.password.encode(),
        bcrypt.gensalt()
    ).decode()

    cursor.execute("""
        INSERT INTO users
        (username, password, role)
        VALUES (?, ?, ?)
    """, (
        user.username,
        hashed_password,
        "student"
    ))

    conn.commit()
    conn.close()

    return {
        "message": "User registered successfully"
    }



@app.post("/login")
async def login_user(user: UserLogin):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM users
        WHERE username = ?
    """, (
        user.username,
    ))

    existing_user = cursor.fetchone()

    if existing_user is None:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not bcrypt.checkpw(
        user.password.encode(),
        existing_user[2].encode()
    ):
        conn.close()
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )
    
    conn.close()

    token = create_access_token(
        {
            "username": existing_user[1],
            "role": existing_user[3]
        }
    )

    return {
        "access_token": token
    }


@app.patch("/complaints/{id}")
async def resolve_complaint(
    id: int,
    authorization: str = Header()
):
    
    token = authorization.replace(
        "Bearer ",
        ""
    )

    payload = verify_token(token)

    role = payload["role"]

    conn = get_connection()

    cursor = conn.cursor()

    if role != "warden":

        conn.close()

        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    cursor.execute("""
        SELECT *
        FROM complaints
        WHERE id = ?
    """, (
        id,
    ))

    complaint = cursor.fetchone()

    if complaint is None:

        conn.close()

        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    cursor.execute("""
        UPDATE complaints
        SET resolved = 1
        WHERE id = ?
    """, (
        id,
    ))

    conn.commit()

    conn.close()

    return {
        "message": "Complaint resolved"
    }


@app.delete("/complaints/{id}")
async def delete_complaint(
    id: int,
    authorization: str = Header()
):
    token = authorization.replace(
        "Bearer ",
        ""
    )

    payload = verify_token(token)

    username = payload["username"]

    role = payload["role"]

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM complaints
        WHERE id = ?
    """, (
        id,
    ))

    complaint = cursor.fetchone()

    if complaint is None:

        conn.close()
        
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    # STUDENT RULES
    if role == "student":

        if complaint[4] != username:

            conn.close()

            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

    # WARDEN RULES
    elif role == "warden":

        if not bool(complaint[5]):

            conn.close()

            raise HTTPException(
                status_code=403,
                detail="Complaint must be resolved before deletion"
            )

    else:

        conn.close()

        raise HTTPException(
            status_code=403,
            detail="Invalid role"
        )

    cursor.execute("""
        DELETE FROM complaints
        WHERE id = ?
    """, (
        id,
    ))

    conn.commit()

    conn.close()

    return {
        "message": "Complaint deleted successfully"
    }