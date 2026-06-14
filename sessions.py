from fastapi import FastAPI
from uuid import uuid4


import redis
app = FastAPI()
r = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses = True
)
@app.post("/login/{username}")
def login(username: str):

    session_id = str(uuid4())

    r.setex(
        f"session:{session_id}",
        86400,  # 1 day
        username
    )

    return {
        "message": "Login successful",
        "session_id": session_id
    }
    
@app.get("/session/{session_id}")
def get_session(session_id: str):

    user = r.get(
        f"session:{session_id}"
    )

    if user:
        return {
            "logged_in_user": user
        }

    return {
        "message": "Session expired or invalid"
    }
    
@app.delete("/logout/{session_id}")
def logout(session_id: str):

    deleted = r.delete(
        f"session:{session_id}"
    )

    if deleted:
        return {
            "message": "Logged out successfully"
        }

    return {
        "message": "Session not found"
    }
@app.get("/session/{session_id}/ttl")
def session_ttl(session_id: str):

    ttl = r.ttl(
        f"session:{session_id}"
    )

    return {
        "seconds_remaining": ttl
    }