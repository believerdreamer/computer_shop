from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order


@receiver(post_save, sender=Order)
def send_order_confirmation_email(sender, instance, created, **kwargs):
    """Отправка подтверждения заказа по email"""
    if created:
        subject = f'Подтверждение заказа #{instance.id}'
        
        # Создаем HTML сообщение
        html_message = render_to_string('shop/email/order_confirmation.html', {
            'order': instance,
        })
        
        # Отправляем email
        send_mail(
            subject=subject,
            message=f'Ваш заказ #{instance.id} успешно создан.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[instance.email],
            html_message=html_message,
            fail_silently=False,
        )
