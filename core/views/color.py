from rest_framework import viewsets

from core.models import Cor
from core.serializers import CorSerializer


class CorViewSet(viewsets.ModelViewSet):
    queryset = Cor.objects.all()
    serializer_class = CorSerializer
