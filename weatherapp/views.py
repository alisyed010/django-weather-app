# from django.shortcuts import render
# import requests
# import datetime

# Create your views here.
# def home(request):

#     if request.method == "POST" and 'city' in request.POST:
#         city = request.POST['city']
#     else:
#         city = 'Delhi'

# def home(request):
    

#     if city in request.POST:
#         city = request.POST ['city']
#     else:
#         city = 'Delhi'

#     context = {
#         'city': city
#     }

#     return render(request, 'home.html', context)


#     url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=118cfcb3522dff8f46bf304b04774d4b'
#     PARAMS = {'units': 'metric'}

#     data = requests.get(url,PARAMS).json()

#     description = data['weather'][0]['description']
#     icon = data['weather'][0]['icon']
#     temp = data['main']['temp']
#     day = datetime.date.today()
    # humidity = data['main']['humidity']
    # pressure = data['main']['pressure']
    # wind_speed = data['wind']['speed']
    # sunrise_timestamp = data['sys']['sunrise']
    # sunset_timestamp = data['sys']['sunset']
    # sunrise_time = datetime.datetime.fromtimestamp(sunrise_timestamp).strftime('%H:%M:%S')
    # sunset_time = datetime.datetime.fromtimestamp(sunset_timestamp).strftime('%H:%M:%S')
    # context = {
    #     'city': city,
    #     'description': description,
    #     'temp': temp,
    #     'humidity': humidity,
    #     'pressure': pressure,
    #     'wind_speed': wind_speed,
    #     'sunrise_time': sunrise_time,
    #     'sunset_time': sunset_time
    # }

    # return render (request, 'weatherapp/index.html', 
    #     {
    #         'city': city,
    #         'description': description,
    #         'icon': icon,
    #         'temp': temp,
    #         'day': day
    #     })

from django.shortcuts import render
import requests
import datetime

def home(request):
    city = "Delhi"  # default value

    if request.method == "POST":
        city = request.POST.get('city', 'Delhi')

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': '118cfcb3522dff8f46bf304b04774d4b',
        'units': 'metric'
    }

    response = requests.get(url, params=params)
    data = response.json()

    # Safety check (VERY IMPORTANT)
    if data.get("cod") != 200:
        context = {'city': city, 'error': 'City not found'}
        return render(request, 'weatherapp/index.html', context)

    context = {
        'city': city,
        'description': data['weather'][0]['description'],
        'icon': data['weather'][0]['icon'],
        'temp': data['main']['temp'],
        'humidity': data['main']['humidity'],
        'pressure': data['main']['pressure'],
        'wind_speed': data['wind']['speed'],
        'sunrise_time': datetime.datetime.fromtimestamp(
            data['sys']['sunrise']
        ).strftime('%H:%M:%S'),
        'sunset_time': datetime.datetime.fromtimestamp(
            data['sys']['sunset']
        ).strftime('%H:%M:%S'),
        'day': datetime.datetime.now().strftime('%A'),
        'date': datetime.datetime.now().strftime('%d %B %Y')
    }

    return render(request, 'weatherapp/index.html', context)
