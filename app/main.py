from fastapi import FastAPI

app = FastAPI(title="ConsentLock")


@app.get("/api/v1/healthz")
def health_check() -> dict[str, str]:
    return {"status": "ok"}