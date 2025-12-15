from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import ContactRequest
from django.conf import settings
# Create your views here.


def home(request):
    return render(request, 'home.html')

def services(request):
    return render(request, 'services.html')

def about(request):
    return render(request, 'about.html')



def offer(request):
    return render(request, 'offer.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        service = request.POST.get("service")
        message = request.POST.get("message")

        ContactRequest.objects.create(
            name=name,
            phone=phone,
            email=email,
            service=service,
            message=message
        )

        # EMAIL către administrator
        send_mail(
            subject=f"Solicitare ofertă – {service}",
            message=f"""
Nume: {name}
Telefon: {phone}
Email: {email}
Serviciu: {service}

Mesaj:
{message}
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=["videosystems00@gmail.com"],
            fail_silently=False,
        )

        return redirect("contact")

    return render(request, "contact.html")
