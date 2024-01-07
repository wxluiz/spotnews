from django.shortcuts import render, redirect
from .forms import CategoryForm, NewsForm
from .models import News


def home(request):
    return render(request, "home.html", {"news": News.objects.all()})


def news_details(request, id):
    return render(
        request,
        "news_details.html",
        {"news_details": News.objects.get(id=id)},
    )


def categories_form(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home-page")

    else:
        form = CategoryForm()

    return render(request, "categories_form.html", {"form": form})


def news_form(request):
    if request.method == "POST":
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home-page")

    else:
        form = NewsForm()

    return render(request, "news_form.html", {"form": form})
