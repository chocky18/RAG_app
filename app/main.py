import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from mangum import Mangum
import logging

# ----------------------------
# Logging
# ----------------------------
logging.basicConfig(level=logging.DEBUG)

# ----------------------------
# FastAPI app
# ----------------------------
app = FastAPI(title="RAG FastAPI Service")

# ----------------------------
# CORS
# ----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# Include routes
# ----------------------------
from routes import chat, health
app.include_router(chat.router, prefix="/api")
app.include_router(health.router, prefix="/api")

# ----------------------------
# Serve frontend safely
# ----------------------------
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
frontend_path = os.path.abspath(frontend_path)

if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=frontend_path), name="static")

    @app.get("/")
    async def root():
        return FileResponse(os.path.join(frontend_path, "index.html"))
else:
    logging.warning(f"Frontend folder not found at {frontend_path}. UI will 404.")

# ----------------------------
# AWS Lambda handler
# ----------------------------
handler = Mangum(app)

# ----------------------------
# Run locally
# ----------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
