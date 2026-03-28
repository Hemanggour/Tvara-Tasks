# Gemini 2.5 Flash – Prompt Forwarder

[⬅️ Back to Workspace Overview](../README.md)

A lightweight FastAPI server that accepts a prompt and forwards it to Google's Gemini 2.5 Flash model, returning the generated response. No Google SDK required — just plain HTTP.

---

## How it works

```
Your request  →  POST /generate  →  Gemini API  →  Response
```

You send a JSON body with a `prompt` field to the local server. The server authenticates with your API key, forwards the prompt to Gemini 2.5 Flash, extracts the generated text, and returns it cleanly. Optionally, pass `"debug": true` to also receive the full raw payload from Gemini.

---

## Project structure

```
.
├── main.py        # FastAPI app
├── .env           # Your API key (never commit this)
└── .env.example   # Template to copy from
```

---

## Step-by-step setup

### 1. Clone or copy the project files

Make sure `main.py` and `.env.example` are in the same directory.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get a Gemini API key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click **Create API key**
3. Copy the generated key

### 4. Create your `.env` file

```bash
cp .env.example .env
```

Open `.env` and paste your key:

```
GEMINI_API_KEY=your_key_here
```

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

### 5. Start the server

```bash
python -m uvicorn main:app --reload --port 8000
```

The server is now running at `http://localhost:8000`.  
`--reload` automatically restarts on code changes — useful during development.

---

## Using the API

### Health check

```bash
curl http://localhost:8000/
```

```json
{ "status": "ok", "hint": "POST /generate" }
```

### Generate a response

```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Explain black holes in simple terms"}'
```

```json
{
  "response": "A black hole is a region of space where gravity is so strong that nothing — not even light — can escape..."
}
```

### Generate with debug (raw Gemini payload)

```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Explain black holes in simple terms", "debug": true}'
```

```json
{
  "response": "A black hole is a region of space...",
  "raw": {
    "candidates": [...],
    "usageMetadata": {...},
    ...
  }
}
```

---

## Interactive docs

FastAPI generates a Swagger UI automatically. Open your browser and visit:

```
http://localhost:8000/docs
```

You can test the `/generate` endpoint directly from the browser — no curl needed.

---

## Request reference

`POST /generate`

| Field    | Type    | Required | Description                                  |
|----------|---------|----------|----------------------------------------------|
| `prompt` | string  | Yes      | The prompt to send to Gemini                 |
| `debug`  | boolean | No       | Return the full raw Gemini response (default: `false`) |

---

## Error reference

| Status | Meaning                                                    |
|--------|------------------------------------------------------------|
| `422`  | Validation error — `prompt` is missing or empty            |
| `500`  | `GEMINI_API_KEY` is not set in your `.env` file            |
| `502`  | Gemini API returned an error (bad key, quota exceeded, etc.) |
