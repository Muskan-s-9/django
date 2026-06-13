from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm

from .forms import PostForm


@login_required
def create_post(request):

    if request.method == "POST":

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False)

            post.user = request.user

            post.save()

            return redirect("create_post")

    else:
        form = PostForm()

    return render(
        request,
        "users/create_post.html",
        {"form": form}
    )

def register(request):

    if request.method == "POST":

        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            print("VALID")
            user = form.save(commit=False)

            user.set_password(form.cleaned_data["password"])

            user.save()

            return redirect("login")
        else:
            print(form.errors)

    else:
        form = UserRegistrationForm()

    return render(
        request,
        "users/register.html",
        {"form": form}
    )