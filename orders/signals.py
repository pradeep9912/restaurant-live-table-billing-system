from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order

@receiver(post_save, sender=Order)
def auto_occupy_table(sender, instance, created, **kwargs):
    if created and instance.table.status == 'AVAILABLE':
        instance.table.status = 'OCCUPIED'
        instance.table.save()
