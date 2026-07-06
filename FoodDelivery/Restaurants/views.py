from django.http import HttpResponse

def restaurants_view(request):
    return HttpResponse("Restaurant List")
