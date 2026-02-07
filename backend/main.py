from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from routes import auth, tasks, users, categories, task_skill, mcp
from src.api.v1.chat_router import router as chat_router
from db import create_db_and_tables

app = FastAPI(title="Todo Web App API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:3001", "http://127.0.0.1:3001"],  # Frontend origins (both localhost variations and common alternative ports)
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(categories.router, prefix="/api/v1/categories", tags=["Categories"])
app.include_router(tasks.router, prefix="/api/v1", tags=["Tasks"])
app.include_router(task_skill.router, prefix="/api/v1", tags=["Task Skill"])
app.include_router(mcp.router, prefix="/api/v1", tags=["MCP"])
app.include_router(chat_router, prefix="/api/v1", tags=["Chat"])

@app.get("/")
def read_root():
    return {"message": "Todo Web App API"}

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Global exception handler for validation errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={
            "error": "Bad Request",
            "details": [str(err) for err in exc.errors()]
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)