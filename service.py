from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_trips_id(db: Session, id: int):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def delete_itinerary_items_id(db: Session, id: int):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        itinerary_items_deleted = record_to_delete.to_dict()
    else:
        itinerary_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_deleted": itinerary_items_deleted},
    }
    return res


async def get_user_trip_collaborators(db: Session):

    query = db.query(models.UserTripCollaborators)

    user_trip_collaborators_all = query.all()
    user_trip_collaborators_all = (
        [new_data.to_dict() for new_data in user_trip_collaborators_all]
        if user_trip_collaborators_all
        else user_trip_collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_trip_collaborators_all": user_trip_collaborators_all},
    }
    return res


async def get_itinerary_items(db: Session):

    query = db.query(models.ItineraryItems)

    itinerary_items_all = query.all()
    itinerary_items_all = (
        [new_data.to_dict() for new_data in itinerary_items_all]
        if itinerary_items_all
        else itinerary_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_all": itinerary_items_all},
    }
    return res


async def get_trips(db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_trips_id(db: Session, raw_data: schemas.PutTripsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    destination: str = raw_data.destination
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    status: str = raw_data.status

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "user_id": user_id,
            "destination": destination,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()
        db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res


async def get_user_trip_collaborators_user_id(db: Session, user_id: int):

    query = db.query(models.UserTripCollaborators)
    query = query.filter(and_(models.UserTripCollaborators.user_id == user_id))

    user_trip_collaborators_one = query.first()

    user_trip_collaborators_one = (
        (
            user_trip_collaborators_one.to_dict()
            if hasattr(user_trip_collaborators_one, "to_dict")
            else vars(user_trip_collaborators_one)
        )
        if user_trip_collaborators_one
        else user_trip_collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_trip_collaborators_one": user_trip_collaborators_one},
    }
    return res


async def get_itinerary_items_id(db: Session, id: int):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    itinerary_items_one = query.first()

    itinerary_items_one = (
        (
            itinerary_items_one.to_dict()
            if hasattr(itinerary_items_one, "to_dict")
            else vars(itinerary_items_one)
        )
        if itinerary_items_one
        else itinerary_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_one": itinerary_items_one},
    }
    return res


async def post_trips(db: Session, raw_data: schemas.PostTrips):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    destination: str = raw_data.destination
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    status: str = raw_data.status

    record_to_be_added = {
        "title": title,
        "status": status,
        "user_id": user_id,
        "destination": destination,
        "start_date_dt": start_date_dt,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def post_itinerary_items(db: Session, raw_data: schemas.PostItineraryItems):
    trip_id: int = raw_data.trip_id
    item_type: str = raw_data.item_type
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    location_name: str = raw_data.location_name
    booking_reference: str = raw_data.booking_reference

    record_to_be_added = {
        "trip_id": trip_id,
        "item_type": item_type,
        "location_name": location_name,
        "start_time_dt": start_time_dt,
        "booking_reference": booking_reference,
    }
    new_itinerary_items = models.ItineraryItems(**record_to_be_added)
    db.add(new_itinerary_items)
    db.commit()
    db.refresh(new_itinerary_items)
    itinerary_items_inserted_record = new_itinerary_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_inserted_record": itinerary_items_inserted_record},
    }
    return res


async def put_user_trip_collaborators_user_id(
    db: Session, raw_data: schemas.PutUserTripCollaboratorsUserId
):
    user_id: int = raw_data.user_id
    trip_id: int = raw_data.trip_id
    permission_level: str = raw_data.permission_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserTripCollaborators)
    query = query.filter(and_(models.UserTripCollaborators.user_id == user_id))
    user_trip_collaborators_edited_record = query.first()

    if user_trip_collaborators_edited_record:
        for key, value in {
            "trip_id": trip_id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "permission_level": permission_level,
        }.items():
            setattr(user_trip_collaborators_edited_record, key, value)

        db.commit()
        db.refresh(user_trip_collaborators_edited_record)

        user_trip_collaborators_edited_record = (
            user_trip_collaborators_edited_record.to_dict()
            if hasattr(user_trip_collaborators_edited_record, "to_dict")
            else vars(user_trip_collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_trip_collaborators_edited_record": user_trip_collaborators_edited_record
        },
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    preferences: str = raw_data.preferences
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "username": username,
        "preferences": preferences,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_user_trip_collaborators(
    db: Session, raw_data: schemas.PostUserTripCollaborators
):
    user_id: int = raw_data.user_id
    trip_id: int = raw_data.trip_id
    permission_level: str = raw_data.permission_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "trip_id": trip_id,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "permission_level": permission_level,
    }
    new_user_trip_collaborators = models.UserTripCollaborators(**record_to_be_added)
    db.add(new_user_trip_collaborators)
    db.commit()
    db.refresh(new_user_trip_collaborators)
    user_trip_collaborators_inserted_record = new_user_trip_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_trip_collaborators_inserted_record": user_trip_collaborators_inserted_record
        },
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    preferences: str = raw_data.preferences
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "preferences": preferences,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_itinerary_items_id(db: Session, raw_data: schemas.PutItineraryItemsId):
    id: int = raw_data.id
    trip_id: int = raw_data.trip_id
    item_type: str = raw_data.item_type
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    location_name: str = raw_data.location_name
    booking_reference: str = raw_data.booking_reference

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))
    itinerary_items_edited_record = query.first()

    if itinerary_items_edited_record:
        for key, value in {
            "id": id,
            "trip_id": trip_id,
            "item_type": item_type,
            "location_name": location_name,
            "start_time_dt": start_time_dt,
            "booking_reference": booking_reference,
        }.items():
            setattr(itinerary_items_edited_record, key, value)

        db.commit()
        db.refresh(itinerary_items_edited_record)

        itinerary_items_edited_record = (
            itinerary_items_edited_record.to_dict()
            if hasattr(itinerary_items_edited_record, "to_dict")
            else vars(itinerary_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_edited_record": itinerary_items_edited_record},
    }
    return res


async def delete_trips_id(db: Session, id: int):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_user_trip_collaborators_user_id(db: Session, user_id: int):

    query = db.query(models.UserTripCollaborators)
    query = query.filter(and_(models.UserTripCollaborators.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_trip_collaborators_deleted = record_to_delete.to_dict()
    else:
        user_trip_collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_trip_collaborators_deleted": user_trip_collaborators_deleted},
    }
    return res
