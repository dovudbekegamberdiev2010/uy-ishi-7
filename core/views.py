from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import APIView
from .models import Car , IshlabChiqaruvchi
from .serializers import CarSerializer , IshlabChiqaruvchiSerializer
from rest_framework.exceptions import NotFound


# Create your views here.

class CarCreateAPI(APIView):
    def get(self , request):
        cars = Car.objects.all()
        serializers = CarSerializer(cars , many = True)
        return Response(serializers.data)

    def post(self , request):
        serializer = CarSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
        

class CarDetailAPI(APIView):
    def get(self , request , carId):
        try:
            cars = Car.objects.get(pk = carId)
        except Car.DoesNotExist:
            raise NotFound("Car not found")

        serializers = CarSerializer(cars)
        return Response(serializers.data)    

    def put(self , request , carId):
        try:
            cars = Car.objects.get(pk = carId)
        except Car.DoesNotExist:
            raise NotFound("Car not found")

        s = CarSerializer(instance = cars, data = self.request.data)
        s.is_valid(raise_exception=True)
        s.save()

        return Response(s.data)

    def delete(self , request , carId):
        try:
            car = Car.objects.get(pk = carId)
        except Car.DoesNotExist:
            raise NotFound("Car not found")

        car.delete()
        return Response(status=204)


class IshlabChiqaruvchiCreateAPI(APIView):
    def get(self , request):
        cars = IshlabChiqaruvchi.objects.all()
        serializers = IshlabChiqaruvchiSerializer(cars , many = True)
        return Response(serializers.data)

    def post(self , request):
        serializer = IshlabChiqaruvchiSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)