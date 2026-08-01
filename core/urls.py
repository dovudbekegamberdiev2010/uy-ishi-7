from django.urls import path , include
from core import views


urlpatterns = [
    path('cars' , views.CarCreateAPI.as_view() , name = 'cars' ),
    path('cars/<int:carId>' , views.CarDetailAPI.as_view() , name = 'cars' ),
    path('ishlab_chiqaruvchi' , views.IshlabChiqaruvchiCreateAPI.as_view() , name = 'ishlab_chiqaruvchi' ),

]



