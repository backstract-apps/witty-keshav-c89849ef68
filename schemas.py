from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    status: Optional[str]=None


class ReadTrips(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class ItineraryItems(BaseModel):
    trip_id: Optional[int]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[Any]=None
    location_name: Optional[str]=None
    booking_reference: Optional[str]=None


class ReadItineraryItems(BaseModel):
    trip_id: Optional[int]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[Any]=None
    location_name: Optional[str]=None
    booking_reference: Optional[str]=None
    class Config:
        from_attributes = True


class UserTripCollaborators(BaseModel):
    user_id: int
    trip_id: int
    permission_level: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserTripCollaborators(BaseModel):
    user_id: int
    trip_id: int
    permission_level: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutTripsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostItineraryItems(BaseModel):
    trip_id: Optional[int]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[str]=None
    location_name: Optional[str]=None
    booking_reference: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserTripCollaboratorsUserId(BaseModel):
    user_id: int = Field(...)
    trip_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserTripCollaborators(BaseModel):
    user_id: int = Field(...)
    trip_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutItineraryItemsId(BaseModel):
    id: int = Field(...)
    trip_id: Optional[int]=None
    item_type: Optional[str]=None
    start_time_dt: Optional[str]=None
    location_name: Optional[str]=None
    booking_reference: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserTripCollaboratorsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_trip_collaborators_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserTripCollaboratorsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_trip_collaborators_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
