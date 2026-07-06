from django.http import HttpResponse

def students_view(request):
    return HttpResponse("Student Information")
