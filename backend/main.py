from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse

# FastApi インスタンス作成
app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/v1/timecard")
async def analyze_timecard(file: UploadFile = File(...)):
    dummy_result = {
        "raw_times": ["08:30", "12:00", "13:00", "17:30"],
        "daily": {
            "start": "08:30",
            "end": "17:30",
            "work_minutes": 480, # 労働時間 8h
            "break_minutes": 60 # 休憩時間 1h
        }
    }
    # ダミーの解析結果を返す JSON レスポンス
    return JSONResponse(content=dummy_result)