from datetime import datetime
from fastapi import FastAPI
import pytz

app = FastAPI()


def get_current_ist_time():
    # Define IST timezone
    ist = pytz.timezone("Asia/Kolkata")

    # Get current time in UTC and convert to IST
    current_time_ist = datetime.now(ist)

    return current_time_ist.strftime("%Y-%m-%d %H:%M:%S %Z%z")


@app.get("/")
async def root():
    return {
        "message": "Hello World",
        "current_time": get_current_ist_time(),
        "timezone": "Asia/Kolkata",
    }
