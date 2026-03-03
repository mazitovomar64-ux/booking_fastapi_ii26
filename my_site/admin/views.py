from my_site.database.models import (UserProfile, Country, City,
                                     Service,Review, RefreshToken, Hotel, HotelImage,
                                     Room, RoomImage, Booking)
from sqladmin import ModelView




class UserProfileAdmin(ModelView, model= UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class CountryAdmin(ModelView, model= Country):
    column_list = [Country.id, Country.country_name]


class CityAdmin(ModelView, model= City):
    column_list = [City.id, City.city_name]


class ServiceAdmin(ModelView, model= Service):
    column_list = [Service.id, Service.service_name]


class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.id, Hotel.hotel_name]


class ReviewAdmin(ModelView, model= Review):
    column_list = [Review.id, Review.text]


class RefreshTokenAdmin(ModelView, model= RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.token]


class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.id, HotelImage.hotel_photo]


class RoomAdmin(ModelView, model= Room):
    column_list = [Room.id, Room.room_number]


class RoomImageAdmin(ModelView, model= RoomImage):
    column_list = [RoomImage.id, RoomImage.room_photo]


class BookingAdmin(ModelView, model= Booking):
    column_list = [Booking.id, Booking.hotel]