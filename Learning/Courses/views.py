from django.http import HttpResponse

def courses_view(request):
    return HttpResponse("Available Courses")
