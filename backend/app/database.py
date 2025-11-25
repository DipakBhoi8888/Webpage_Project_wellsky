from datetime import datetime
from typing import Dict, Optional
import uuid
import os
from google.cloud import firestore

# Configure Firestore to use emulator
os.environ['FIRESTORE_EMULATOR_HOST'] = 'localhost:8080'

# Initialize Firestore client
db = firestore.Client(project='google-cloud-firestore-emulator')

# Collection reference
USERS_COLLECTION = 'users'

def save_user(user_data: dict) -> str:
    """Save user to Firestore"""
    user_id = str(uuid.uuid4())
    user_data['id'] = user_id
    user_data['created_at'] = datetime.utcnow().isoformat()
    
    # Save to Firestore
    db.collection(USERS_COLLECTION).document(user_id).set(user_data)
    
    return user_id

def get_user(user_id: str) -> Optional[dict]:
    """Get user by ID"""
    doc_ref = db.collection(USERS_COLLECTION).document(user_id)
    doc = doc_ref.get()
    
    if doc.exists:
        return doc.to_dict()
    return None

def get_all_users() -> list:
    """Get all users"""
    users_ref = db.collection(USERS_COLLECTION)
    docs = users_ref.stream()
    
    return [doc.to_dict() for doc in docs]