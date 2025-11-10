from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from app.routes import users, courses, admissions
from app.database import engine, Base

app = FastAPI(title="University Admission Portal")

# Create tables asynchronously at startup
@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Include routers
app.include_router(users.router)
app.include_router(courses.router)
app.include_router(admissions.router)

# Register Tortoise ORM if you’re also using it for some models
register_tortoise(
    app,
    db_url="sqlite://university.db",
    modules={"models": ["app.models.users", "app.models.university"]},
    generate_schemas=True,
    add_exception_handlers=True,
)
