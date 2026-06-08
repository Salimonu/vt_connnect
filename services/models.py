from django.db import models
from django.conf import settings

from core.models.types import ServiceTypes, NetworkTypes, TransactionCategories
from core.models.codes import PlanCodes
from core.models.choices import StatusChoices
from transactions.models import Transaction


class DataPlan(models.Model):
    network = models.CharField(max_length=20, choices=NetworkTypes.choices)
    plan_code = models.CharField(max_length=100, choices=PlanCodes.choices)
    amount = models.DecimalField(max_digits=10, decimal_places=2)


class ServiceRequest(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    transaction = models.OneToOneField(Transaction, on_delete=models.SET_NULL, null=True, blank=True, related_name='service_request')
    service_type = models.CharField(max_length=20, choices=ServiceTypes.choices)
    network = models.CharField(max_length=50, choices=NetworkTypes.choices)
    phone_number = models.CharField(max_length=15)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    data_plan = models.ForeignKey(DataPlan, on_delete=models.SET_NULL, null=True, blank=True)
    provider = models.CharField(max_length=50)
    provider_reference = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=10, choices=StatusChoices.choices)
    api_response = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.service_type} - {self.transaction.amount}"
    

# Later
class AirtimePurchase(models.Model):
    pass

class DataPurchase(models.Model):
    pass

class CableSubscription(models.Model):
    pass

class ElectricityPurchase(models.Model):
    pass

class ExamPinPurchase(models.Model):
    pass


