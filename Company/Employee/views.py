from django.http import HttpResponse

def employee_view(request):
    return HttpResponse("This is Employee")
