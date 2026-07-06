from django.http import HttpResponse

def accounts_view(request):
    return HttpResponse("Account Details")
