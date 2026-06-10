from fastapi import FastAPI
import redis

app = FastAPI()

r = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses = True
)

@app.get("/")
def home():
    return {"message": "FastAPI with Redis"}

@app.get("/session")
def get_session():
    session = r.get("session")
    if session:
        return {"session": session}
    else:
        return {"message": "Session expired or not found"}
    
@app.post("/user/{username}")
def create_user(username:str, age: int, place: str):
    key = f"user:{username}"
    r.hset(
        key,
        mapping = {
            "name" : username,
            "age" : age,
            "place": place
        }
    )
    r.expire(key, 20)  
    return {"message": f"User created: {username}"}

@app.get("/user/{username}")
def get_user(username:str):
    user = r.hgetall(f"user:{username}")
    if user:
        return {"user": user}
    else:
        return {"message": "User not found"}
    
@app.delete("/user/{username}")
def delete_user(username: str):
    result = r.delete(f"user:{username}")

    if result:
        return {"message": f"User {username} deleted"}
    
    return {"message": "User not found"}