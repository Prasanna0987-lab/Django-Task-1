from django.http import HttpResponse

def loans_view(request):
    return HttpResponse("Loan Details")
