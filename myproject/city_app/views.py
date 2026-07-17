from django.shortcuts import render

def index(request):
    return render(request, 'city_index.html')

def news(request):
    return render(request, 'news.html')

def management(request):
    return render(request, 'management.html')

def facts(request):
    return render(request, 'facts.html')

def contacts(request):
    return render(request, 'contacts.html')