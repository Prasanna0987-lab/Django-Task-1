from django.http import HttpResponse

def members_view(request):
    return HttpResponse("Member Information")
