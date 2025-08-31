from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse
import pytz

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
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
def root():
    return {
        "message": "Hello World",
        "current_time": get_current_ist_time(),
        "timezone": "Asia/Kolkata",
    }


@app.get("/cron")
def run_cron_job():
    """
    This endpoint is designed to be triggered by a Vercel cron job.
    """
    # Here you would put the code for your scheduled task
    # For example, sending emails, processing data, etc.

    print("Cron job was invoked! 🥳")

    return JSONResponse(content={"message": "Cron was invoked"})
