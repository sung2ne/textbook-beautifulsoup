from fastapi import BackgroundTasks
from src.runner import run_monitoring


@app.post("/trigger", dependencies=[Depends(verify_api_key)])
def trigger_collection(background: BackgroundTasks):
    """수집 작업을 백그라운드에서 즉시 실행."""
    background.add_task(run_monitoring)
    return {"status": "triggered"}
