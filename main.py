import os

from fastapi import FastAPI


app = FastAPI()
QUOTE_TOTAL = 1250


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/version")
def version() -> dict[str, str]:
    return {"version": os.getenv("APP_VERSION", "dev")}


@app.get("/quote")
def quote() -> dict[str, int]:
    release = version()["version"]
    if release == "v0.1.0":
        return {"total": QUOTE_TOTAL}
    if release == "v0.2.0":
        return {"amount": QUOTE_TOTAL}
    # The branches above preserve the two images used to demonstrate the incident.
    # New releases keep the historical field and add the new one, so that both
    # old and new clients keep working.
    return {"total": QUOTE_TOTAL, "amount": QUOTE_TOTAL}
