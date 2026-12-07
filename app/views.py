from django.shortcuts import render


def index(request):
    """Render the landing page."""
    return render(request, 'app/index.html')
