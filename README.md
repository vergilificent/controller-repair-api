# Controller Repair Tracker API

A FastAPI application for tracking controller repairs.

## Features
- Create repair profiles
- View all repairs or individual repairs
- Update repair status
- Delete completed repairs

## Installation
```bash
pip install -r requirements.txt
```

## Run
```bash
uvicorn main:app --reload
```

## Endpoints
- GET `/` - Welcome message
- GET `/broken_controller/` - Get all repairs
- POST `/broken_controller/{id}` - Create new repair
- GET `/broken_controller{id}` - Get specific repair
- PUT `/broken_controller{id}` - Update repair
- DELETE `/broken_controller{id}` - Delete repair