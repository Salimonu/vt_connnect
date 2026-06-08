from django.db import models


class TransactionTypes(models.TextChoices):
        CREDIT = 'credit', 'Credit'
        DEBIT = 'debit', 'Debit'

class TransactionCategories(models.TextChoices):
        WALLET_FUNDING = 'Wallet_funding', 'Wallet Funding'
        AIRTIME_PURCHASE = 'airtime_purchase', 'Airtime Purchase'
        DATA_PURCHASE = 'data_purchase', 'Data Purchase'
        REFUND = 'refund', 'Refund'
    

class ServiceTypes(models.TextChoices):
        AIRTIME = 'airtime', 'Airtime'
        DATA = 'data', 'Data'


class NetworkTypes(models.TextChoices):
        MTN = 'mtn', 'MTN'
        AIRTEL = 'airtel', 'Airtel'
        GLO = 'glo', 'Glo'
        NINE_MOBILE = '9mobile', '9mobile'
