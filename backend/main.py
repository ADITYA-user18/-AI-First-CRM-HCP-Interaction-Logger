from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from routers.interactions import router as interactions_router
from routers.chat import router as chat_router

# Create all tables on startup (graceful if DB not yet running)
try:
    Base.metadata.create_all(bind=engine)
    print("[OK] Database tables created/verified.")
except Exception as e:
    print(f"[WARN] DB connection warning: {e}")
    print("   Set GROQ_API_KEY and DATABASE_URL in .env and restart.")

app = FastAPI(
    title="AI-First CRM – HCP Module",
    description="LangGraph-powered CRM for pharmaceutical field representatives",
    version="1.0.0",
)

# ── CORS ──────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────
app.include_router(interactions_router)
app.include_router(chat_router)


@app.get("/")
def root():
    return {
        "message": "AI-First CRM HCP Module API",
        "docs": "/docs",
        "version": "1.0.0",
    }


@app.get("/health")
def health():
    return {"status": "ok"}
