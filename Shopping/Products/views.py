from django.http import HttpResponse

def products_view(request):
    return HttpResponse("Welcome to Products")
