from fastapi import FastAPI
from routers.leave_router import router

app = FastAPI()

app.include_router(router)