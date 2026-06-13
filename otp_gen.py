from fastapi import FastAPI
import redis
from random import randint
app = FastAPI()
r = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses = True
)

@app.post("/generate_otp/{username}")
def generate_otp(username: str):
    otp = str(randint(100000,999999))
    r.setex(
        f"otp:{username}",
        60,
        otp
    )
    return {"message":"otp generated","OTP":otp}
    


@app.post("/verify-otp/{username}/{otp}")
def verify_otp(username: str, otp: str):
    stored_otp = r.get(f"otp:{username}")
    if stored_otp is None:
        return {"message":"OTP not found or OTP Expired"}
    if stored_otp == otp:
        r.delete(f"otp:{username}")
        return {"messgae":"OTP Verified"}
    return {"message":"OTP Not Valid"}
    