from fastapi import FastAPI
import redis
from random import randint
app = FastAPI()
r = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses = True
)

@app.get("/profile/{username}")
def get_profile(username: str):
    cached = r.get(f"Profile of :{username}")
    if cached:
        return {
            "source": "redis",
            "data":cached
        }
    data = f"Profile of :{username}"
    r.setex(
        f"Profile of :{username}",
        30,
        data
    )
    
    return {
        "source":"db",
        "data" : data
    }