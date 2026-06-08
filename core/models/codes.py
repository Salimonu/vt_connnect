from django.db import models


class PlanCodes(models.TextChoices):
        ABC = 'abc', 'SME 1GB 30days'
        EFG = 'efg', 'CG 2GB 7days'
        