from django.http import HttpResponse

def doctor_view(request):
    return HttpResponse("This is Doctor")
