from fastapi import FastAPI
import redis

app = FastAPI()

r = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses = True
)

# @app.get("/")
# def home():
#     return {"message": "FastAPI with Redis"}

# @app.get("/session")
# def get_session():
#     session = r.get("session")
#     if session:
#         return {"session": session}
#     else:
#         return {"message": "Session expired or not found"}
    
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

@app.post("/task/{task}")
def create_task(task: str):
    r.lpush("tasks", task)
    return {"message": f"Task added: {task}"}

@app.get("/tasks")
def get_tasks():
    tasks = r.lrange("tasks", 0, -1)
    return {"tasks": tasks}

@app.delete("/task")
def delete_task():
    task = r.rpop("tasks")
    if task:
        return {"message": f"Task removed: {task}"}
    else:
        return {"message": "No tasks to remove"}
    
@app.post("/like/{post_id}/{username}")
def like_post(post_id: int, username:str):
    r.sadd(f"likes:{post_id}",username)
    return {"message":"post liked"}

@app.get("/like/{post_id}")
def get_likes(post_id: int):
    likes = list(r.smembers(f"likes:{post_id}"))
    return {"likes":likes}

@app.get("/like/{post_id}/count")
def get_count(post_id : int):
    cnt = r.scard(f"likes:{post_id}")
    return {"Like Count":cnt}

@app.delete("/like/{post_id}/{username}")
def unlike_post(post_id:int,username:str):
    r.srem(f"likes:{post_id}",username)
    return {"message":"like removed"}

@app.post("/score/{username}/{score}")
def add_score(username:str, score:int):
    r.zadd("leaderboard",{username:score})
    return {"message":"score added"}

@app.get("/leaderboard")
def get_leaderboard():
    data = r.zrevrange("leaderboard",0,-1,withscores=True)
    return {"leaderboard":data}

@app.get("/rank/{username}")
def get_rank(username:str):
    rank = r.zrevrank("leaderboard",username)
    return {"rank":rank+1}
    