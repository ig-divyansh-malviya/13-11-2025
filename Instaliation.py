""" 🧱 Step 1: Create a new Django project

In your Terminal, go to the folder where you want your app to live (like Desktop or Documents):

cd ~/Desktop


Now run this command to create a new Django project named myproject 👇

django-admin startproject myproject


This creates a folder like this:

myproject/
  manage.py
  myproject/
    __init__.py
    settings.py
    urls.py
    asgi.py
    wsgi.py

⚙️ Step 2: Go inside the project folder
cd myproject

🚀 Step 3: Run the Django development server

Run this command inside the myproject folder:

python3 manage.py runserver


✅ If everything is fine, you’ll see something like this:

Starting development server at http://127.0.0.1:8000/

🌐 Step 4: Open your Django project in browser

Now just open your browser (Safari / Chrome) and go to:

👉 http://127.0.0.1:8000/

You’ll see the Django default welcome page — that means your setup works! 🎉

🧩 Step 5: (Optional) Create your own Django app inside project

If you want to add your own app (like “blog” or “main”):

python3 manage.py startapp main


This creates a folder named main/.

Then open myproject/settings.py and add 'main', to the INSTALLED_APPS list:

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'main',
]

🖊️ Step 6: Create a simple view and URL

In main/views.py, replace everything with this:

from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello from Django on MacBook M2!")


Now open myproject/urls.py and edit it like this:

from django.contrib import admin
from django.urls import path
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),  # This will show your home page
]

🧠 Step 7: Run again and test
python3 manage.py runserver


Then visit 👉 http://127.0.0.1:8000/

You’ll now see “Hello from Django on MacBook M2!” on your browser 😎

Would you like me to tell you how to open this project in VS Code (and run the Django server directly from there)? That’ll make editing and running much easier."""