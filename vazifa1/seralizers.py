from rest_framework.serializers import ModelSerializer
from .models import Vazifa1, Car, Telefon


class Vazifa1Serializer(ModelSerializer):
    class Meta:
        model = Vazifa1
        fields = "__all__"


class CarSerializer(ModelSerializer):
    class Meta:
        model = Car
        fields = "__all__"


class TelefonSerializer(ModelSerializer):
    class Meta:
        model = Telefon
        fields = "__all__"



