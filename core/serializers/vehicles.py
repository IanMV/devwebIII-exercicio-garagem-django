from rest_framework import serializers

from core.models import Veiculo
from core.serializers import UserSerializer


class VeiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veiculo
        fields = '__all__'


class VeiculoDetailSerializer(serializers.ModelSerializer):
    usuario = UserSerializer(read_only=True)

    class Meta:
        model = Veiculo
        fields = '__all__'
