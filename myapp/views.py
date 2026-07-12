from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime, timedelta

def current_datetime(request):
    now = datetime.now()
    return HttpResponse(f"Текущие дата и время: {now.strftime('%Y-%m-%d %H:%M:%S')}")

def multiplication_table(request):
    html = '<table border="1">'
    for i in range(1, 11):
        html += '<tr>'
        for j in range(1, 11):
            html += f'<td>{i * j}</td>'
        html += '</tr>'
    html += '</table>'
    return HttpResponse(html)

def programmer_day(request):
    year = datetime.now().year
    day = datetime(year, 1, 1) + timedelta(days=255)
    return HttpResponse(f"День программиста в {year} году: {day.strftime('%d.%m.%Y')}")