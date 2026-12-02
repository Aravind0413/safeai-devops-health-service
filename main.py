from fastapi import FastAPI

app = FastAPI(
    title="SafeAI DevOps Service",
    description="A small service for practicing DevOps and site reliability engineering.",
    version="1.0.0",
)


@app.get("/", tags=["service"])
def welcome() -> dict[str, str]:
    """Return a welcome message and basic service information."""
    return {
        "message": "Welcome to the SafeAI DevOps Service!",
        "service": app.title,
        "version": app.version,
        "docs": "/docs",
    }


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Report that the process is able to serve requests."""
    return {"status": "healthy"}
