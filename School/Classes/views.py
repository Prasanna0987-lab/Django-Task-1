from django.http import HttpResponse

def classes_view(request):
    return HttpResponse("Class Information")
