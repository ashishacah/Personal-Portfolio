from django.shortcuts import render
from django.http import HttpResponse    

from django.core.mail import send_mail
from django.conf import settings

from home import forms


def home(request):
    if request.method == "POST":
        form = forms.ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']  

        # Compose email
        subject = f"New contact form submission from {name}"
        message_body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        from_email = settings.EMAIL_HOST_USER
        to_email = [settings.EMAIL_HOST_USER]  # Send to yourself

        # Send email
        send_mail(subject, message_body, from_email, to_email)

        return render(request, 'home.html', {'success': True})

    return render(request, 'home.html')
def project(request):
    project_list = [
        {
            'title': 'Online Bus Ticketing',
            'desc': 'Web application to book bus tickets online with seat selection, payment simulation, and ticket download.',
                'thumbnail': 'images/bus.jpg',
            'link': 'project1/index.html'
        },
        {
            'title': 'Billing Management System',
            'desc': 'A simple billing system for invoice generation, sales tracking, and basic reporting features.',
                'thumbnail': 'images/bill.jpg',
            'link': 'project2/index.html'
        }
    ]

    return render(request, 'project.html', {'projects': project_list})

def skills (request):
    return render(request,'skills.html')
def service (request):  
    return render(request,'service.html')
def education (request):
    return render(request,'education.html')
def about (request):
    return render(request,'about.html')
def contact (request):
    if request.method == "POST":
        form = forms.ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']  

        # Compose email
        subject = f"New contact form submission from {name}"
        message_body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        from_email = settings.EMAIL_HOST_USER
        to_email = [settings.EMAIL_HOST_USER]  # Send to yourself

        # Send email
        send_mail(subject, message_body, from_email, to_email)

        return render(request, 'contact.html', {'success': True})

    return render(request, 'contact.html')
# Create your views here.
