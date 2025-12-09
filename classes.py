from typing import Optional, List
from pydantic import BaseModel
import datetime as dt

class Person(BaseModel):
    id: Optional[str] = None
    full_name: Optional[str] = None
    short_name: Optional[str] = None
    date_of_birth: Optional[str] = None  # "YYYY-MM-DD"
    gender: Optional[str] = None  # "male" / "female"
    
    position: Optional[str] = None
    position_short: Optional[str] = None
    department: Optional[str] = None
    organization: Optional[str] = None
    organization_short: Optional[str] = None
    role: Optional[str] = None  # Технадзор, Подрядчик, Заказчик и т.д.

    appointment_doc: Optional[str] = None
    appointment_doc_number: Optional[str] = None
    appointment_doc_date: Optional[str] = None
    appointment_doc_type: Optional[str] = None

    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None

    signature_path: Optional[str] = None
    stamp_required: Optional[bool] = None

    qualification: Optional[str] = None
    certificates: Optional[List[str]] = []
    experience_years: Optional[int] = None


class Organization(BaseModel):
    id: Optional[str] = None
    full_name: Optional[str] = None
    type: Optional[str] = None
    name: Optional[str] = None
    inn: Optional[str] = None
    kpp: Optional[str] = None
    ogrn: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None  # Заказчик, Подрядчик, Генподрядчик и т.д.
    representative: Optional[Person] = None


class Object(BaseModel):
    id: Optional[str] = None
    name: Optional[str] = None
    city: Optional[str] = None
    address: Optional[dict] = None
    project_number: Optional[str] = None
    stage: Optional[str] = None  # этап строительства
    type_of_work: Optional[str] = None  # Например "Слаботочные системы"
    date_start: Optional[dt.datetime] = None
    date_end: Optional[dt.datetime] = None
