from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.report_schema import ReportCreate, ReportResponse, ReportUpdate
from app.crud import report_crud
from app.config.database import get_db

router = APIRouter()

@router.post("/", response_model=ReportResponse)
def create_report(report: ReportCreate, db: Session = Depends(get_db)):
    return report_crud.create_report(db, report)

@router.get("/", response_model=list[ReportResponse])
def list_reports(type: str | None = None, db: Session = Depends(get_db)):
    return report_crud.get_reports(db, type)

@router.get("/{id}", response_model=ReportResponse)
def get_report(id: int, db: Session = Depends(get_db)):
    report = report_crud.get_report_by_id(db, id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report

@router.put("/{id}", response_model=ReportResponse)
def update_report(id: int, update_data: ReportUpdate, db: Session = Depends(get_db)):
    updated = report_crud.update_report(db, id, update_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Report not found")
    return updated
