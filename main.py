from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pytz
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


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


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
