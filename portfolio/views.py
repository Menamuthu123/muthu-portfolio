from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def academics(request):
    return render(request, 'academics.html')

def cca(request):
    return render(request, 'cca.html')

def leadership(request):
    return render(request, 'leadership.html')

def via(request):
    return render(request, 'via.html')

def internships(request):
    return render(request, 'internships.html')

def peer_support_leader(request):
    return render(request, 'peer_support_leader.html')

def contact(request):
    return render(request, 'contact.html')