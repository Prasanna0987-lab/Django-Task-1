from django.http import HttpResponse

def menu_view(request):
    return HttpResponse("Food Menu")
