from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Account
from .forms import AmountForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.http import HttpResponse

def base(request):
    return render(request, "base.html")   

def register(request):
    if request.method =="POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form":form})

def home(request):
    return render(render, "home.html")

@login_required
def dashboard(request):
    account, created = Account.objects.get_or_create(user=request.user)
    return render(request, "dashboard.html", {"account": account})


@login_required
def deposit(request):
    account = Account.objects.get(user=request.user)

    if request.method == "POST":
        form = AmountForm(request.POST)
        if form.is_valid():
            account.balance += form.cleaned_data["amount"]
            account.save()
            return redirect("dashboard")
    else:
        form = AmountForm()

    return render(request, "deposit.html", {"form": form})


@login_required
def withdraw(request):
    account = Account.objects.get(user=request.user)

    if request.method == "POST":
        form = AmountForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data["amount"]
            if amount <= account.balance:
                account.balance -= amount
                account.save()
                return redirect("dashboard")
            else:
                form.add_error("amount", "Insufficient balance")
    else:
        form = AmountForm()

    return render(request, "withdraw.html", {"form": form})