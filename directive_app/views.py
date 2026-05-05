from django.shortcuts import render

def directive_home(request):
    return render(request, 'directive_app/index.html')