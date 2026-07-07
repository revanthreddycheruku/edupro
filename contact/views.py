from django.shortcuts import render

# Create your views here.
# contact/views.py
from django.core.mail import send_mail
from django.shortcuts import render
from django.http import HttpResponse

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        send_mail(
            f'Message from {name}',  # Subject
            message,  # Message
            email,  # From email
            ['reddyrevanth2005@gmail.com'],  # To email
            fail_silently=False,
        )
        return render(request, 'contact.html')
    return render(request, 'contact.html')
