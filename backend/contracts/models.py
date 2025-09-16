from django.db import models

class ContractTemplate(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class ContractField(models.Model):
    template = models.ForeignKey(ContractTemplate, on_delete=models.CASCADE, related_name="fields")
    field_name = models.CharField(max_length=100)
    field_type = models.CharField(max_length=50, choices=[("text", "Text"), ("number", "Number"), ("date", "Date")])
    is_required = models.BooleanField(default=True)