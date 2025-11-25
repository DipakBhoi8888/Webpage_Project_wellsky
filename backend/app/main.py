from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models import UserRegistration, UserResponse
from .database import save_user, get_all_users
from .email_service import send_welcome_email

app = FastAPI(title="Registration API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/register", response_model=UserResponse)
async def register_user(user: UserRegistration, background_tasks: BackgroundTasks):
    """Register new user"""
    try:
        user_data = {
            "email": user.email,
            "username": user.username,
            "full_name": user.full_name,
        }
        user_id = save_user(user_data)
        
        # Send email in background
        background_tasks.add_task(send_welcome_email, user.email, user.username)
        
        return UserResponse(
            id=user_id,
            email=user.email,
            username=user.username,
            message="Registration successful! Check your email."
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/users")
async def list_users():
    """List all registered users"""
    return {"users": get_all_users()}

@app.get("/health")
async def health():
    return {"status": "healthy"}