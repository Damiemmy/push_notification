from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def NotificationPageView(request):

    return render(request,'notification_page.html')