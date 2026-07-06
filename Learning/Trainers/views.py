from django.http import HttpResponse

def trainers_view(request):
    return HttpResponse("Trainer Dashboard")
