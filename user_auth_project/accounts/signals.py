from django.db.models.signals import  post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.core.mail import send_mail


@receiver(post_save, sender=User)
def welcome_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            subject='User Registration Confirmation',
            message='Thank you for registering with us!',
            from_email='aiswaryavineed@gmail.com',
            recipient_list=[instance.email],
            fail_silently=True
        )
        # Download the helper library from https://www.twilio.com/docs/python/install
        import os
        from twilio.rest import Client


        from dotenv import load_dotenv
        load_dotenv()
        import os
        account_sid =os.getenv('account_sid')
        auth_token =os.getenv('auth_token')
        client = Client(account_sid,auth_token)

        message = client.messages.create(
            to="+916238167030",
            from_="+17372508034",
            body="sms_appointment_reminders",
        )

        print(message.sid)

