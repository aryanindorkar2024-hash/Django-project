from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import redirect, render

PLACES = [
    {"name": "The blue hour in Jodhpur", "region": "RAJASTHAN · INDIA", "days": "4 days", "price": "₹18,500", "image": "jodhpur", "tag": "CULTURE"},
    {"name": "A slower kind of Goa", "region": "KONKAN COAST · INDIA", "days": "5 days", "price": "₹22,000", "image": "goa", "tag": "COAST"},
    {"name": "Into the tea country", "region": "MUNNAR · KERALA", "days": "3 days", "price": "₹14,800", "image": "munnar", "tag": "NATURE"},
]

def home(request):
    return render(request, "trips/home.html", {"places": PLACES})

def destinations(request):
    return render(request, "trips/destinations.html", {"places": PLACES})

def journey(request):
    return render(request, "trips/journey.html", {"place": PLACES[0]})

def about(request):
    return render(request, "trips/about.html")

def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        identifier = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=identifier, password=password)
        if user:
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}.")
            return redirect("home")
        messages.error(request, "Those details did not match an account. Check them and try again.")
    return render(request, "trips/login.html")

def signup_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm = request.POST.get("confirm_password", "")
        if not name or not email or not password or not confirm:
            messages.error(request, "Please complete every field.")
        elif password != confirm:
            messages.error(request, "Your passwords do not match.")
        elif User.objects.filter(username=email).exists() or User.objects.filter(email=email).exists():
            messages.error(request, "An account with this email already exists. Try logging in.")
        else:
            try:
                validate_password(password)
            except ValidationError as exc:
                for error in exc.messages:
                    messages.error(request, error)
            else:
                first_name = name.split()[0]
                user = User.objects.create_user(username=email, email=email, password=password, first_name=first_name)
                login(request, user)
                messages.success(request, f"Your account is ready, {first_name}. Let’s find your next somewhere.")
                return redirect("home")
    return render(request, "trips/signup.html")

def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been signed out.")
    return redirect("home")
