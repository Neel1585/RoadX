from django.shortcuts import render
import re
import pandas as pd
import json
from datetime import datetime

def extract_coordinates(url):

    patterns = [

        r'!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)',

        r'@(-?\d+\.\d+),(-?\d+\.\d+)',

        r'query=(-?\d+\.\d+),(-?\d+\.\d+)',

        r'q=(-?\d+\.\d+),(-?\d+\.\d+)'
    ]

    for pattern in patterns:

        match = re.search(pattern, url)

        if match:
            return (
                float(match.group(1)),
                float(match.group(2))
            )

    return None, None

# Create your views here.
def home(request):
    
    return render(request, 'home.html')

def spots(request):


    df = pd.read_csv("accident_dataset.csv")

    heat_data = []
    
    severity_map = {
        "Low": 0.3,
        "Medium": 0.6,
        "High": 0.8,
        "Critical": 1.0
    }

    for _, row in df.iterrows():

        heat_data.append([
            float(row["latitude"]),
            float(row["longitude"]),
            severity_map.get(row["severity"], 0.5)
        ])

    return render(
        request,
        "spots.html",
        {
            "heat_data": json.dumps(heat_data)
        }
    )

def register_spot(request):
    
    if request.method == 'POST':
        
        date = datetime.now().date()
        time = datetime.now().time()
        
        if(request.POST.get("map_url")):
            latitude,longitude = extract_coordinates(request.POST.get("map_url"))
        
        if(request.POST.get("latitude") and request.POST.get("longitude")):
            latitude = request.POST.get("latitude")
            longitude = request.POST.get("longitude")
        
        severity = request.POST.get("severity")
        road_condition = request.POST.get("road_condition")
        weather = request.POST.get("weather")
        vehicles_involved = request.POST.get("vehicles_involved")
        injuries = request.POST.get("injuries")
        
        new_data = {
            "date" : date,
            "time" : time,
            "latitude": latitude,
            "longitude": longitude,
            "severity": severity,
            "road_condition": road_condition,
            "weather": weather,
            "vehicles_involved": vehicles_involved,
            "injuries": injuries
        }
        
        df = pd.DataFrame([new_data])

        df.to_csv(
            "accident_dataset.csv",
            mode="a",
            header=False,
            index=False
        )
        
        return render(request,'home.html')
    
    return render(request, 'register_spot.html')

def about(request):
    
    return render(request, 'about.html')