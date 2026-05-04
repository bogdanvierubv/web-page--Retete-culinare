from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.http import HttpResponse
from .models import Recipe
from .forms import RecipeForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http.request import HttpRequest
from django.http import HttpResponseForbidden
from django.contrib.auth import login, logout
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Recipe

def home(request: HttpRequest):
    q = request.GET.get("q")

    if q:
        recipes_list = Recipe.objects.filter(title__icontains=q).order_by('title')
    else:
        recipes_list = Recipe.objects.all().order_by('title')

    paginator = Paginator(recipes_list, 4)  # 2 rețete pe pagină
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'recipe/home.html', {
        'page_obj': page_obj,
        'q': q,   # util pentru a păstra textul în câmpul de căutare
    })


# create a recipe

def add_recipe(request: HttpRequest):
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            new_recipe = form.save(commit=False)
            new_author= request.user
            new_recipe.save()
            return redirect('home')
    else:
        form = RecipeForm()
    return render(request, 'recipe/add_recipe.html', {'form': form})

def recipe_detail(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    return render(request, 'recipe/recipe_detail.html', {'recipe': recipe})

def recipes_by_date(request):
    recipes_list = Recipe.objects.all().order_by('-date_added')

    paginator = Paginator(recipes_list, 4)  # 4 rețete pe pagină
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'recipe/recipes_by_date.html', {'page_obj': page_obj})

def recipes_by_name(request):
    recipes = Recipe.objects.all().order_by('title')
    return render(request, 'recipe/recipes_by_name.html', {'page_obj': recipes})

def edit_recipe(request: HttpRequest, pk: pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if recipe.author != request.user:
        return HttpResponseForbidden("Nu  aveti permisiunea de a edita aceasta reteta.")
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('recipe_detail', id=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)
        return render(request, 'recipe/add_recipe.html', {'form': form, 'title': 'Editeaza reteta'})


def delete_recipe(request, pk: pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if recipe.author != request.user:
        return HttpResponseForbidden("Nu  aveti permisiunea de a sterge aceasta reteta.")
    if request.method == 'POST':
        recipe.delete()
        return redirect('home')
    return render(request, 'recipe/recipe_confirm_delete.html', {'recipe': recipe})

def search_recipe(request: HttpRequest, pk: id):
    q = request.GET.get("q")
    if q is None:
        recipes = Recipe.objects.all()
    else:
        recipes = Recipe.objects.filter(title__contains=q).all()
        print(recipes)
        return render(request, 'Recipe/home.html', {'recipes': recipes})

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            #  ca sa salvan userul in baza de date
            form.save()
            return redirect("login")
    else:
        # este HTTP GET request
        form = UserCreationForm()
    return render (request, "accounts/register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render (request, "recipe/login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("home")

