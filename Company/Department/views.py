from django.http import HttpResponse

def department_view(request):
    return HttpResponse("This is Department")
