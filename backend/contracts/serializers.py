from rest_framework import serializers
from .models import ContractTemplate, ContractField

class ContractFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContractField
        fields = '__all__'

class ContractTemplateSerializer(serializers.ModelSerializer):
    fields = ContractFieldSerializer(many=True, read_only=True)

    class Meta:
        model = ContractTemplate
        fields = '__all__'