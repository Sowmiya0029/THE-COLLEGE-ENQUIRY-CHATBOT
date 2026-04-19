import json
import pickle
import numpy as np
from django.http import JsonResponse
from sklearn.metrics.pairwise import cosine_similarity
from .ml.preprocess import clean_text
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

with open("chat/ml/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("chat/ml/chatbot_model.pkl", "rb") as f:
    X, answers = pickle.load(f)

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("index")
        else:
            messages.error(request, "Invalid username or password")
            
    return render(request, "login.html")

def logout_user(request):
    logout(request)
    return redirect('login_page')

def register_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # Saves the new user
            username = form.cleaned_data.get('username')
            messages.success(request, f"Account created for {username}! You can now log in.")
            return redirect('login_page')  # Redirect to your login page
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})

@login_required
def index(request):
    return render(request, "index.html")

@csrf_exempt
def chat_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_input = clean_text(data.get("message", ""))

        user_vec = vectorizer.transform([user_input])
        similarities = cosine_similarity(user_vec, X)
        idx = np.argmax(similarities)

        if similarities[0][idx] < 0.2:
            reply = "Sorry, I didn't understand that 😅"
        else:
            reply = answers[idx]

        return JsonResponse({"response": reply})

