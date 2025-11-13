from pydantic import BaseModel

class ReportBase(BaseModel):
    type: str
    description: str
    photoUrl: str | None = None
    location: str

class ReportCreate(ReportBase):
    pass

class ReportUpdate(BaseModel):
    status: str

class ReportResponse(ReportBase):
    id: int
    status: str

    class Config:
        orm_mode = True
