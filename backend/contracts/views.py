from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import ContractTemplate, ContractField
from .serializers import ContractTemplateSerializer, ContractFieldSerializer

class ContractTemplateViewSet(viewsets.ModelViewSet):
    queryset = ContractTemplate.objects.all()
    serializer_class = ContractTemplateSerializer

class ContractFieldViewSet(viewsets.ModelViewSet):
    queryset = ContractField.objects.all()
    serializer_class = ContractFieldSerializer