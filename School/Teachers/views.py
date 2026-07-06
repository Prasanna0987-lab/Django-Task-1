from django.http import HttpResponse

def teachers_view(request):
    return HttpResponse("Teacher Information")
