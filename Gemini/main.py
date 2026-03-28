#!/usr/bin/env python3
"""
Gemini 2.5 Flash – prompt forwarder (FastAPI).

Install deps:
    pip install fastapi uvicorn httpx python-dotenv

Create a .env file in the same directory:
    GEMINI_API_KEY=your_key_here

Run server:
    python -m uvicorn main:app --reload --port 8000
"""

import os

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

load_dotenv()

# ── Config ────────────────────────────────────────────────────────────────────

GEMINI_ENDPOINT = (
    "https://generativelanguage.googleapis.com/v1beta"
    "/models/gemini-2.5-flash:generateContent"
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# ── Core ──────────────────────────────────────────────────────────────────────

def build_payload(prompt: str) -> dict:
    return {"contents": [{"parts": [{"text": prompt}]}]}


def extract_text(raw: dict) -> str:
    return (
        raw.get("candidates", [{}])[0]
           .get("content", {})
           .get("parts", [{}])[0]
           .get("text", "<no text in response>")
    )


async def call_gemini(prompt: str) -> dict:
    """Send prompt to Gemini; return dict with text + raw response."""
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            GEMINI_ENDPOINT,
            params={"key": GEMINI_API_KEY},
            json=build_payload(prompt),
        )

    if resp.status_code != 200:
        raise httpx.HTTPStatusError(
            f"Gemini returned {resp.status_code}: {resp.text}",
            request=resp.request,
            response=resp,
        )

    raw = resp.json()
    return {"text": extract_text(raw), "raw": raw}


# ── FastAPI ───────────────────────────────────────────────────────────────────

app = FastAPI(
    title="Gemini Proxy",
    description="Forwards prompts to Gemini 2.5 Flash.",
    version="1.0.0",
)


class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="Prompt to send to Gemini.")
    debug: bool = Field(False, description="Include raw Gemini payload in response.")


class GenerateResponse(BaseModel):
    response: str
    raw: dict | None = None


@app.get("/", tags=["health"])
async def health():
    return {"status": "ok", "hint": "POST /generate"}


@app.post("/generate", response_model=GenerateResponse, tags=["gemini"])
async def generate(body: GenerateRequest):
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is not set. Add it to your .env file.",
        )

    try:
        result = await call_gemini(body.prompt)
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=502, detail=str(exc))

    return GenerateResponse(
        response=result["text"],
        raw=result["raw"] if body.debug else None,
    )
