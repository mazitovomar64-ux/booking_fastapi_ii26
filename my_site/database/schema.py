from pydantic import BaseModel, EmailStr
from .models import StatusChoices,RoleChoices,TypeChoices
from datetime import date, datetime
from typing import Optional

class UserProfileOutSchema(BaseModel):
    id: int
    username: str
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    age: int
    phone_number: Optional[int]
    user_image: Optional[str]
    role: RoleChoices
    date_registration: date


class UserProfileInputSchema(BaseModel):
    username: str
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[int]
    user_image: Optional[str]
    role: RoleChoices


class UserLoginSchema(BaseModel):
    login: str
    password: str


class CountryOutSchema(BaseModel):
    user_id: int
    country_name: str
    country_image: str


class CountryInputSchema(BaseModel):
    user_id: int
    country_name: str
    country_image: str


class CityOutSchema(BaseModel):
    id: int
    country_id: int
    city_name: str
    city_image: str



class CityInputSchema(BaseModel):
    country_id: int
    city_name: str
    city_image: str


class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str


class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: str


class HotelOutSchema(BaseModel):
    id: int
    country_id: int
    city_id: int
    hotel_name: str
    postal_code: int
    street: str
    hotel_stars: Optional[int]
    description: Optional[str]
    service_id: int
    user_id: int


class HotelInputSchema(BaseModel):
    country_id: int
    city_id: int
    hotel_name: str
    postal_code: int
    street: str
    hotel_stars: Optional[int]
    description: Optional[str]
    service_id: int
    user_id: int


class HotelImageOutSchema(BaseModel):
    id: int
    hotel_id: int
    hotel_photo: str


class HotelImageInputSchema(BaseModel):
    id: int
    hotel_id: int
    hotel_photo: str


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    room_type: TypeChoices
    status_room: StatusChoices
    price: int
    room_description: Optional[str]


class RoomInputSchema(BaseModel):
    hotel_id: int
    room_number: int
    room_type: TypeChoices
    status_room: StatusChoices
    price: int
    room_description: Optional[str]


class RoomImageInputSchema(BaseModel):
    room_id: int
    room_photo: str


class RoomImageOutSchema(BaseModel):
    id: int
    room_id: int
    room_photo: str



class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    text: Optional[str]
    rating: int
    created_date: datetime



class ReviewInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    text: Optional[str]
    rating: int


class BookingOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date
    created_date: datetime



class BookingInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: date
