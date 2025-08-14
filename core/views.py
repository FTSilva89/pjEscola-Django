from django.shortcuts import render

def index(request):
    # função para redenrizar a página html.
    return render (request, template_name='index.html')