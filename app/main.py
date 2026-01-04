from fastapi import FastAPI
from app.routers import router
from app.db import engine,Base

# Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
app=FastAPI()
app.include_router(router)

@app.get("/")
def root():
    return{
        "message":"this is a root function"
    }
