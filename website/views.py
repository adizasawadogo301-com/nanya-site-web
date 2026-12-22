from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render
from django.core.mail import send_mail
from django.conf import settings
from .data import DOMAINS, SERVICES
from .models import ContactMessage, ServiceRequest
def home(request):
    return render(request, "website/home.html", {"domains": DOMAINS})
def about(request):
    return render(request, "website/about.html")
def domains(request):
    return render(request, "website/domains.html", {"domains": DOMAINS})
def domain_detail(request, slug):
    domain = next((item for item in DOMAINS if item["slug"] == slug), None)
    if domain is None:
        raise Http404
    return render(request, "website/domain.html", {"domain": domain})
def services(request):
    return render(request, "website/services.html", {"services": SERVICES})
def partners(request):
    partners = [
        {"name": "Sonacom", "logo": "website/images/partners/sonacom.jpeg"},
        {"name": "SUNU Bank", "logo": "website/images/partners/sunu-bank.png"},
        {"name": "GIZ", "logo": "website/images/partners/giz.png"},
        {"name": "STEEL CUBE", "logo": "website/images/partners/steel-cube.jpeg"},
        {"name": "WAPAC", "logo": "website/images/partners/wapac.png"},
        {"name": "MANUMETAL", "logo": "website/images/partners/manufacture-mp.png"},
        {"name": "Solo Tomate", "logo": "website/images/partners/sl-togo.png"},
        {"name": "HYDRO LUB Sa", "logo": "website/images/partners/inno-lube.png"},
        {"name": "MGTM (MEGA)", "logo": "website/images/partners/m2tm.png"},
        {"name": "A-Finances (Finance,Gestion & Stratégie)", "logo": "website/images/partners/a-finances.jpeg"},
        {"name": "TOROMETAL", "logo": "website/images/partners/steel-guide.png"},
        {"name": "FLEXIMETAL", "logo": "website/images/partners/pleximetal-bizo-health.png"},
        {"name": "BIZO-HEALTH", "logo": "website/images/partners/pleximetal-bizo-health.png"},
        {"name": "LK", "logo": "website/images/partners/lk.png"},
        {"name": "GS (Voyage)", "logo": "website/images/partners/gs-plus.png"},
        {"name": "SOLIM (LOME-KARA-LOME)", "logo": "website/images/partners/solim.jpeg"},
    ]
    return render(request, "website/partners.html", {"partners": partners})
def realizations(request):
    return render(request, "website/realizations.html")
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", " ")
        email =request.POST.get("email", " ")
        phone = request.POST.get("phone", " ")
        subject =  request.POST.get("subject"," ")
        message = request.POST.get("message"," ")
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message,
        )
        send_mail(
            subject=f"Nouveau message NANYA :{subject}",
            message=(
                f"Nom :{name}\n"
                f"E-mail :{email}  \n"
                f"Téléphone :{phone}\n"
                f"Object :{subject}\n\n"
                f"Message :{message}\n"
            ),
     from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=["adizasawadogo301@gmail.com"],
            fail_silently=False,   
 )
        messages.success(request,"Votre message à bien été envoyé.")
        return redirect("contact")
    return render(request, "website/contact.html")
                
def service_request(request):
     if request.method == "POST":
        demande = ServiceRequest.objects.create(
            name=request.POST.get("name", ""),
            organization=request.POST.get("organization", ""),
            email=request.POST.get("email", ""),
            phone=request.POST.get("phone", ""),
            service=request.POST.get("service", ""),
            message=request.POST.get("message", ""),
        )
        send_mail(
             subject=f"Nouvelle demande NANYA :{demande.service}",
             message=(
                 f"Nom : {demande.name}\n"
                 f"Organization : {demande.organization}\n"
                 f"E-mail : {demande.email}\n"
                 f"Téléphone : {demande.phone}\n"
                 f"Service : {demande.service}\n\n"
                 f"Message : {demande.message}"
             ),
             from_email=settings.DEFAULT_FROM_EMAIL,
             recipient_list=["adizasawadogo301@gmail.com"],
        )
        messages.success(request, "Votre demande a bien été enregistrée.")
        return redirect("service_request")

     return render(request, "website/request.html", {"domains": DOMAINS})


def location(request):
    return render(request, "website/location.html")
