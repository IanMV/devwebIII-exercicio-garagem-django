from rest_framework import viewsets

from core.models import Veiculo
from core.serializers import VeiculoDetailSerializer, VeiculoSerializer


class VeiculoViewSet(viewsets.ModelViewSet):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer

    def get_serializer_class(self):
        if self.action in {"list", "retrieve"}:
            return VeiculoDetailSerializer
        return VeiculoSerializer
