#!/bin/bash
# Start emulators
docker-compose up -d

# Start FastAPI
uvicorn app.main:app --reload --host 0.0.0.0 --port 8088

# python -m uvicorn app.main:app --reload 