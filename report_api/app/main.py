from fastapi import FastAPI
from app.routes import report_routes
from app.config.database import Base, engine

# Membuat tabel otomatis jika belum ada
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Report Management",
    description="API untuk melaporkan dan mengelola barang hilang/tertumukan",
    version="1.0.0"
)

# Register router
app.include_router(report_routes.router, prefix="/api/reports", tags=["Reports"])

@app.get("/")
def root():
    return {"message": "Welcome to Report Management API"}