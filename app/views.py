from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import QuoteRequest


from .forms import QuoteRequestForm, RegisterForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def send_enquiry(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        guests = request.POST.get("guests")
        message = request.POST.get("message")

        # TEMP: print (next step = DB + email)
        print(name, email, phone, guests, message)

        return JsonResponse({"success": True})



# =========================================================
# HOME VIEW – Event Quote Request
# =========================================================

def home(request):
    if request.method == 'POST':
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            quote = form.save(commit=False)   # do NOT save yet
            quote.user = request.user         # 🔗 attach logged-in user
            quote.save()                      # now save to DB

            messages.success(
                request,
                "Your quote request has been successfully registered! "
                "We will contact you shortly."
            )
            return redirect('home')
        else:
            messages.error(
                request,
                "Please correct the errors below and resubmit."
            )
    else:
        form = QuoteRequestForm()

    return render(request, 'index.html', {'form': form})

# =========================================================
# REGISTER VIEW
# =========================================================
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


# =========================================================
# LOGIN VIEW
# =========================================================
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


# =========================================================
# LOGOUT VIEW
# =========================================================
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect("home")

@login_required
def my_quotes(request):
    quotes = QuoteRequest.objects.filter(user=request.user)
    return render(request, "my_quotes.html", {"quotes": quotes})

@login_required
def update_quote(request, pk):
    quote = QuoteRequest.objects.get(id=pk, user=request.user)

    if request.method == "POST":
        form = QuoteRequestForm(request.POST, instance=quote)
        if form.is_valid():
            form.save()
            messages.success(request, "Quote updated successfully!")
            return redirect("my_quotes")
    else:
        form = QuoteRequestForm(instance=quote)

    return render(request, "update_quote.html", {"form": form})

@login_required
def delete_quote(request, pk):
    quote = QuoteRequest.objects.get(id=pk, user=request.user)
    quote.delete()
    messages.success(request, "Quote deleted successfully!")
    return redirect("my_quotes")


