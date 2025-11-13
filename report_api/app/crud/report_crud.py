from sqlalchemy.orm import Session
from app.models.report_model import Report
from app.schemas.report_schema import ReportCreate, ReportUpdate

def create_report(db: Session, report: ReportCreate):
    db_report = Report(
        type=report.type,
        description=report.description,
        photoUrl=report.photoUrl,
        location=report.location
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

def get_reports(db: Session, report_type: str | None = None):
    query = db.query(Report)
    if report_type:
        query = query.filter(Report.type == report_type)
    return query.all()

def get_report_by_id(db: Session, report_id: int):
    report = db.query(Report).filter(Report.id == report_id).first()
    return report

def update_report(db: Session, report_id: int, update_data: ReportUpdate):
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        return None
    report.status = update_data.status
    db.commit()
    db.refresh(report)
    return report
