from fastapi import FastAPI
import redis
app = FastAPI()
r = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses = True
)

@app.get("/otp/{username}")
def otp(username:str):
    key = f"rate_limit :{username}"
    cnt = r.incr(key)
    if cnt ==1:
        r.expire(key,60)
        
    if cnt>5:
        return {"message":"too many requests"}
    
    return {
        "message": "OTP sent",
        "Requests Used": cnt,
        "Requests Pending": 5-cnt
    }