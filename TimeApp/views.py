from django.shortcuts import render
import datetime
# Create your views here

def time(request):
    print("welcomme")
    now = datetime.datetime.now()
    data = {
        'time': now.strftime('%H:%M:%S')
    }

    print(data['time'])
    return render(request, "TimeApp/time.html", context = data)

