from sqlalchemy import Integer, String, Enum,DateTime, Date, ForeignKey,Text, SmallInteger
from sqlalchemy.orm import Mapped,mapped_column,relationship
from .db import Base
from typing import Optional,List
from enum import Enum as PyEnum
from datetime import datetime, date


class RoleChoices(str,PyEnum):
    client = 'client'
    owner = 'owner'


class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    first_name: Mapped[str] = mapped_column(String(32), nullable=True)
    last_name: Mapped[str] = mapped_column(String(32), nullable=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer,nullable=True)
    phone_number: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    user_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), nullable=True, default=RoleChoices.client)
    date_registration: Mapped[date] = mapped_column(Date, default=date.today)



    country: Mapped[List['Country']] = relationship(back_populates='user',
                                                   cascade='all, delete-orphan')
    hotel: Mapped[List['Hotel']] = relationship(back_populates='user',
                                                cascade='all, delete-orphan')
    review: Mapped[List['Review']] = relationship(back_populates='user',
                                                  cascade='all, delete-orphan')
    booking: Mapped[List['Booking']] = relationship(back_populates='user',
                                                  cascade='all, delete-orphan')
    refresh_token: Mapped[List['RefreshToken']] = relationship(back_populates='user',
                                                               cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped[UserProfile] = relationship(back_populates='refresh_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow())

    def __str__(self):
        return f'{self.user}, {self.token}'

class Country(Base):
    __tablename__ = 'country'


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped[UserProfile] = relationship(back_populates='country')
    country_name: Mapped[str] = mapped_column(String, unique=True)
    country_image: Mapped[str] = mapped_column(String)



    city: Mapped[List['City']] = relationship(back_populates='country',
                                              cascade='all, delete-orphan')
    hotel: Mapped[List['Hotel']] = relationship(back_populates='country',
                                                cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.country_name}, {self.country_image}'


class City(Base):
    __tablename__ = 'city'


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped[Country] = relationship(back_populates='city')
    city_name: Mapped[str] = mapped_column(String(32), unique=True)
    city_image: Mapped[str] = mapped_column(String)


    hotel: Mapped[List['Hotel']] = relationship(back_populates='city',
                                                cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.country}, {self.city_name}'


class Service(Base):
    __tablename__ = 'service'


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(32), unique=True)
    service_image: Mapped[str] = mapped_column(String)

    hotel: Mapped[List['Hotel']] = relationship(back_populates='service',
                                                cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.service_name}, {self.service_image}'


class Hotel(Base):
    __tablename__ = 'hotel'


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped[Country] = relationship(back_populates='hotel')
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    city: Mapped[City] = relationship(back_populates='hotel')
    hotel_name: Mapped[str] = mapped_column(String)
    postal_code: Mapped[int] = mapped_column(SmallInteger)
    street: Mapped[str] = mapped_column(String)
    hotel_stars: Mapped[int] = mapped_column(SmallInteger)
    description: Mapped[Optional[str]] = mapped_column(Text,nullable=True)
    service_id: Mapped[int] = mapped_column(ForeignKey('service.id'))
    service: Mapped[Service] = relationship(back_populates='hotel')
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped[UserProfile] = relationship(back_populates='hotel')


    hotel_image: Mapped[List['HotelImage']] = relationship(back_populates='hotel',
                                                           cascade='all, delete-orphan')
    room: Mapped[List['Room']] = relationship(back_populates='hotel',
                                              cascade='all, delete-orphan')
    review: Mapped[List['Review']] = relationship(back_populates='hotel',
                                                  cascade='all, delete-orphan')
    booking: Mapped[List['Booking']] = relationship(back_populates='hotel',
                                                cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.hotel_name}, {self.hotel_stars}'


class HotelImage(Base):
    __tablename__ = 'hotel_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(back_populates='hotel_image')
    hotel_photo: Mapped[str] = mapped_column(String)


    def __str__(self):
        return f'{self.hotel}, {self.hotel_photo}'


class TypeChoices(str,PyEnum):
    luxury = 'luxury'
    junior_suite = 'junior suite'
    economy = 'economy'
    family = 'family'
    single = 'single'



class StatusChoices(str, PyEnum):
    Busy = 'Busy'
    Free = 'Free'
    Booked = 'Booked'



class Room(Base):
    __tablename__ = 'room'


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(back_populates='room')
    room_number: Mapped[int] = mapped_column(Integer, unique=True)
    room_type: Mapped[TypeChoices] = mapped_column(Enum(TypeChoices), nullable=True, default=TypeChoices.single)
    status_room: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), nullable=True, default=StatusChoices.Busy)
    price: Mapped[int] = mapped_column(Integer)
    room_description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    room_image: Mapped[List['RoomImage']] = relationship(back_populates='room',
                                                           cascade='all, delete-orphan')
    booking: Mapped[List['Booking']] = relationship(back_populates='room',
                                                cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.hotel}, {self.room_number}'


class RoomImage(Base):
    __tablename__ = 'room_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room: Mapped[Room] = relationship(back_populates='room_image')
    room_photo: Mapped[str] = mapped_column(String)


    def __str__(self):
        return f'{self.room}, {self.room_photo}'


class Review(Base):
    __tablename__ = 'review'


    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped[UserProfile] = relationship(back_populates='review')
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(back_populates='review')
    text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    rating: Mapped[int] = mapped_column(SmallInteger)
    created_date: Mapped[datetime] = mapped_column(Date, default=date.today)

    def __str__(self):
        return f'{self.user}, {self.text}'


class Booking(Base):
    __tablename__ = 'booking'


    id: Mapped[int] = mapped_column(Integer,primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped[UserProfile] = relationship(back_populates='booking')
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(back_populates='booking')
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room: Mapped[Room] = relationship(back_populates='booking')
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow())


    def __str__(self):
        return f'{self.user}, {self.hotel}'