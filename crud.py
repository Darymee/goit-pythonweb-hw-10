from datetime import date, timedelta
from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Contact
from schemas import ContactCreate, ContactUpdate


def get_contacts(
    db: Session,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
):
    query = db.query(Contact)

    if first_name:
        query = query.filter(Contact.first_name.ilike(f"%{first_name}%"))
    if last_name:
        query = query.filter(Contact.last_name.ilike(f"%{last_name}%"))
    if email:
        query = query.filter(Contact.email.ilike(f"%{email}%"))

    return query.all()


def get_contact(db: Session, contact_id: int):
    return db.query(Contact).filter(Contact.id == contact_id).first()


def create_contact(db: Session, contact: ContactCreate):
    existing = db.query(Contact).filter(Contact.email == contact.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    db_contact = Contact(**contact.model_dump())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact


def update_contact(db: Session, contact_id: int, contact_data: ContactUpdate):
    db_contact = get_contact(db, contact_id)
    if not db_contact:
        return None

    update_data = contact_data.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing = (
            db.query(Contact)
            .filter(Contact.email == update_data["email"], Contact.id != contact_id)
            .first()
        )
        if existing:
            raise HTTPException(status_code=400, detail="Email already exists")

    for key, value in update_data.items():
        setattr(db_contact, key, value)

    db.commit()
    db.refresh(db_contact)
    return db_contact


def delete_contact(db: Session, contact_id: int):
    db_contact = get_contact(db, contact_id)
    if not db_contact:
        return None

    db.delete(db_contact)
    db.commit()
    return db_contact


def safe_birthday_for_year(birthday: date, year: int) -> date:
    try:
        return birthday.replace(year=year)
    except ValueError:
        return date(year, 2, 28)


def get_upcoming_birthdays(db: Session):
    contacts = db.query(Contact).all()
    today = date.today()
    next_week = today + timedelta(days=7)
    result = []

    for contact in contacts:
        birthday_this_year = safe_birthday_for_year(contact.birthday, today.year)

        # якщо день народження вже минув — беремо наступний рік
        if birthday_this_year < today:
            birthday_this_year = safe_birthday_for_year(
                contact.birthday, today.year + 1
            )

        if today <= birthday_this_year <= next_week:
            result.append(contact)

    return result
