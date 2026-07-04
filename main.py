from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI(title="Subhash Palepu - Resume")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

TEMPLATES_DIR = Path("templates")


@app.get("/", response_class=HTMLResponse)
async def profile_card():
    """Serve the profile card page."""
   #html_content = (TEMPLATES_DIR / "profile.html").read_text()
    html_content = (TEMPLATES_DIR / "profile.html").read_text(encoding="utf-8")
    return HTMLResponse(content=html_content)


@app.get("/resume", response_class=HTMLResponse)
async def full_resume():
    """Serve the full resume page."""
    #html_content = (TEMPLATES_DIR / "resume.html").read_text()
    html_content = (TEMPLATES_DIR / "resume.html").read_text(encoding="utf-8")
    return HTMLResponse(content=html_content)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
