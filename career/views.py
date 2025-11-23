from django.shortcuts import render 
from django.http import HttpResponse
from django.shortcuts import render, redirect
# from django.contrib.auth.forms import custom_user_creation_form
from .forms import CustomUserCreationForm
from django.contrib.auth import login
from django.contrib.auth import login, authenticate
from .forms import EmailLoginForm

# Create your views here.
def index(request):
    return render(request,'index.html')

# from django.contrib.auth import authenticate, login

def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=True)

            # Authenticate the user using email as username
            user = authenticate(username=user.username, password=form.cleaned_data['password1'])
            if user is not None:
                login(request, user)  # now Django knows which backend
                return redirect('index')
    else:
        form = CustomUserCreationForm()
    return render(request, "signup.html", {"form": form})


# Login view
def login_view(request):
    if request.method == "POST":
        form = EmailLoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data['user']
            login(request, user)
            return redirect('index')  # redirect after login
    else:
        form = EmailLoginForm()
    return render(request, "login.html", {"form": form})

def fitfiender(request):
    return render(request,'fitfiender.html')

def dashboard(request):
    return render(request,'dashboard.html')

def recommendation(request):
    return render(request,'recommendation.html')

def settings(request):
    return render(request,'settings.html')
def password_reset_request(request):
    return render(request, 'password-reset_form.html')
def content(request):
    return render(request, 'content.html')

