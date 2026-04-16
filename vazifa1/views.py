from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Vazifa1, Car, Telefon
from .seralizers import Vazifa1Serializer, CarSerializer, TelefonSerializer


class Vazifa1CreateApiView(ListCreateAPIView):
    queryset = Vazifa1.objects.all()
    serializer_class = Vazifa1Serializer


class Vazifa1DetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Vazifa1.objects.all()
    serializer_class = Vazifa1Serializer


class CarListCreateApiView(ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer


class CarDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer


class TelefonListCreateApiView(ListCreateAPIView):
    queryset = Telefon.objects.all()
    serializer_class = TelefonSerializer


class TelefonDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Telefon.objects.all()
    serializer_class = TelefonSerializer
