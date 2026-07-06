from django.http import HttpResponse

def orders_view(request):
    return HttpResponse("Welcome to Orders")
