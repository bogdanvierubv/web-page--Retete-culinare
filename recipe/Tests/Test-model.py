from django.test import TestCase, Client
from django.contrib.auth.models import User
from ..models import Recipe
from django.urls import reverse

class RecipeTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.recipe = Recipe.objects.create(title='Clatite', description='Clatite', cooking_time='Nedefinit', owner=self.user)


    def test_authentication_required_for_add(self):
        response = self.client.get(reverse('add_recipe'))
        self.assertEqual(response.status_code, 302)  # Redirect la login pentru anonimi

    def test_create_recipe_authenticated(self):
        self.client.login(username='testuser', password='Abc12345!')
        response = self.client.post(reverse('add_recipe'), {
            'title': 'Ciorbă',
            'description': 'Ciorbă gustoasă',
            'cooking_time': '40 minute',
        })
        self.assertEqual(response.status_code, 302)  # Redirect după creare

    def test_edit_recipe_permission(self):
        other_user = User.objects.create_user(username='testuser', password='Abc12345!')
        self.client.login(username='testuser', password='Abc12345!')
        response = self.client.get(reverse('edit_recipe', args=[self.recipe.id]))
        self.assertEqual(response.status_code, 403)  # Forbidden dacă utilizatorul nu e owner

    def test_search_recipe(self):
        response = self.client.get(reverse('home'), {'q': 'Clatite'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Clatite')

def test_recipe_detail_page(self):
    response = self.client.get(reverse('recipe_detail', args=[self.recipe.id]))
    self.assertEqual(response.status_code, 200)
    self.assertContains(response, 'Pizza')
    self.assertContains(response, 'Pizza cu blat subtire si crocant')
