from rest_framework import viewsets

from core.models import Modelo
from core.serializers import ModeloSerializer


class ModeloViewSet(viewsets.ModelViewSet):
    queryset = Modelo.objects.all()
    serializer_class = ModeloSerializer
