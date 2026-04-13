from fastapi import FastAPI
from database import engine, Base
from routes import user, news

app = FastAPI()

# Create tables in database
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(user.router)
app.include_router(news.router)
