from django.shortcuts import render
from django.contrib.auth.decorators import login_required
# Create your views here.
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import JsonResponse
from google.generativeai import GenerativeModel, configure
#import generative_ai as genai


# Configure the generative model
configure(api_key="AIzaSyCEBjp1Ofq-dHyeUsIrCpv-KheVbHvd9uU")
model = GenerativeModel("gemini-1.5-pro")
#model = GenerativeModel('gemini-1.5-flash')
@login_required(login_url='/accounts/login')
def botx(request):
    if request.method == "POST":
        prompt = request.POST.get("prompt")
        if prompt:
            response = model.generate_content(prompt)
            print(prompt)
            return JsonResponse({"text": response.text})
    return render(request, "botx.html")
@login_required(login_url='/accounts/login')
def quizx(request):
    if request.method == "POST":
        prompt = request.POST.get("prompt")
        if prompt:
            quiz = " give quiz questions on "
            response = model.generate_content(quiz+prompt)
            print(quiz+prompt)
            return JsonResponse({"text": response.text})
    return render(request, "quizx.html")
