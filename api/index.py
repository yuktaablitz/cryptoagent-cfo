"""Vercel entry point: serves the planning API under /api (the web UI is index.html at the site root)."""
import os
import sys

from fastapi import FastAPI

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "fetch_agent"))
from agent import app as agent_app  # noqa: E402

app = FastAPI()
app.mount("/api", agent_app)
