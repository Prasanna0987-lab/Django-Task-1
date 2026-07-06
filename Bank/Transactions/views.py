from django.http import HttpResponse

def transactions_view(request):
    return HttpResponse("Transaction History")
