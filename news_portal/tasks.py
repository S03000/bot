from celery import shared_task
from django.core.mail import send_mail
from .models import Newsletter


@shared_task
def send_newsletter_campaign(subject, message):
    emails = list(Newsletter.objects.filter(is_active=True).values_list('email', flat=True))
    if emails:
        send_mail(subject, message, 'no-reply@news.local', emails, fail_silently=True)
    return len(emails)
