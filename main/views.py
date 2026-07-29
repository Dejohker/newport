from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')

def blog(request):
    return render(request, 'blog.html')

def contact(request):
    return render(request, 'contact.html')

def elements(request):
    return render(request, 'elements.html')

def main(request):
    return render(request, 'main.html')

def services(request):
    return render(request, 'services.html')

def single_blog(request):
    return render(request, 'single-blog.html')


def works_details(request):
    return render(request, 'works_details.html')

def works(request):
    return render(request, 'works.html')


