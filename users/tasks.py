from celery import shared_task
import time

@shared_task
def send_welcome_email(username):

    print("Sending email to:", username)

    time.sleep(10)

    print("Email sent successfully")