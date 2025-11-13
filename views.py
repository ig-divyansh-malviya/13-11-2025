from django.http import HttpResponse
from django.shortcuts import redirect

def app1_view(request):
    return HttpResponse("This is App1's view.")

def redirect_to_app2(request):
    return redirect('/app2/')  # Redirect to App2's URL