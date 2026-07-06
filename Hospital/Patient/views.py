from django.http import HttpResponse

def patient_view(request):
    return HttpResponse("This is Patient")
