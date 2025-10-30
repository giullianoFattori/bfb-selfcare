from fastapi import FastAPI

from .api import contact, experiences, projects, skills

app = FastAPI(title="Portfolio Backend", version="0.1.0")


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(projects.router)
app.include_router(skills.router)
app.include_router(experiences.router)
app.include_router(contact.router)
