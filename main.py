from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import ContactCreate, ContactUpdate, ContactResponse
from crud import (
    get_contacts,
    get_contact,
    create_contact,
    update_contact,
    delete_contact,
    get_upcoming_birthdays,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Contacts API",
    description="REST API for storing and managing contacts",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Contacts API is running"}


@app.post(
    "/contacts/", response_model=ContactResponse, status_code=status.HTTP_201_CREATED
)
def create_new_contact(contact: ContactCreate, db: Session = Depends(get_db)):
    return create_contact(db, contact)


@app.get("/contacts/", response_model=list[ContactResponse])
def read_contacts(
    first_name: str | None = Query(None, description="Search by first name"),
    last_name: str | None = Query(None, description="Search by last name"),
    email: str | None = Query(None, description="Search by email"),
    db: Session = Depends(get_db),
):
    return get_contacts(db, first_name=first_name, last_name=last_name, email=email)


@app.get("/contacts/{contact_id}", response_model=ContactResponse)
def read_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = get_contact(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact


@app.put("/contacts/{contact_id}", response_model=ContactResponse)
def update_existing_contact(
    contact_id: int, contact_data: ContactUpdate, db: Session = Depends(get_db)
):
    contact = update_contact(db, contact_id, contact_data)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact


@app.delete("/contacts/{contact_id}", response_model=ContactResponse)
def delete_existing_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = delete_contact(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact


@app.get("/contacts/upcoming/birthdays", response_model=list[ContactResponse])
def upcoming_birthdays(db: Session = Depends(get_db)):
    return get_upcoming_birthdays(db)
