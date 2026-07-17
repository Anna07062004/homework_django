from django.shortcuts import render
import datetime

def song(request):
    return render(request, 'song.html', {
        'language': 'English',
        'text': 'We are the champions, my friends\nAnd we\'ll keep on fighting till the end',
        'artist': 'Queen'
    })

def song_fr(request):
    return render(request, 'song.html', {
        'language': 'Français',
        'text': 'Nous sommes les champions, mes amis\nEt nous continuerons à nous battre jusqu\'à la fin',
        'artist': 'Queen'
    })

def song_de(request):
    return render(request, 'song.html', {
        'language': 'Deutsch',
        'text': 'Wir sind die Meister, meine Freunde\nUnd wir werden bis zum Ende kämpfen',
        'artist': 'Queen'
    })

def song_es(request):
    return render(request, 'song.html', {
        'language': 'Español',
        'text': 'Somos los campeones, mis amigos\nY seguiremos luchando hasta el final',
        'artist': 'Queen'
    })

def toyota(request):
    return render(request, 'car.html', {
        'brand': 'Toyota',
        'country': 'Япония',
        'founded': 1937,
        'popular_models': ['Camry', 'Corolla', 'RAV4', 'Land Cruiser']
    })

def honda(request):
    return render(request, 'car.html', {
        'brand': 'Honda',
        'country': 'Япония',
        'founded': 1948,
        'popular_models': ['Civic', 'Accord', 'CR-V', 'Pilot']
    })

def renault(request):
    return render(request, 'car.html', {
        'brand': 'Renault',
        'country': 'Франция',
        'founded': 1899,
        'popular_models': ['Clio', 'Megane', 'Captur', 'Duster']
    })

def weekday(request):
    today = datetime.datetime.now().weekday()
    
    days = {
        0: 'Понедельник',
        1: 'Вторник',
        2: 'Среда',
        3: 'Четверг',
        4: 'Пятница',
        5: 'Суббота',
        6: 'Воскресенье'
    }
    
    colors = {
        0: '#e3f2fd',  
        1: '#fce4ec',  
        2: '#e8f5e9',  
        3: '#fff3e0',  
        4: '#f3e5f5',  
        5: '#e0f7fa',  
        6: '#fff9c4'   
    }
    
    return render(request, 'weekday.html', {
        'day_name': days[today],
        'bg_color': colors[today]
    })

def headphones(request):
    model = request.GET.get('model', '')
    
    headphones_data = {
        'budslive': {
            'name': 'Samsung Galaxy Buds Live',
            'type': 'Вкладыши',
            'battery': '6 часов',
            'features': ['Шумоподавление', 'Беспроводная зарядка', 'Формат "бобы"']
        },
        'airpods': {
            'name': 'Apple AirPods',
            'type': 'Вкладыши',
            'battery': '5 часов',
            'features': ['Шумоподавление', 'Пространственное аудио', 'Чип H1']
        },
        'airpodspro': {
            'name': 'Apple AirPods Pro',
            'type': 'Вкладыши с амбушюрами',
            'battery': '4.5 часов',
            'features': ['Активное шумоподавление', 'Адаптивный эквалайзер', 'Пространственное аудио']
        },
        'sony': {
            'name': 'Sony WH-1000XM4',
            'type': 'Полноразмерные',
            'battery': '30 часов',
            'features': ['Превосходное шумоподавление', 'LDAC кодек', 'Интеллектуальное управление']
        }
    }
    
    if model and model in headphones_data:
        return render(request, 'headphones.html', {
            'headphone': headphones_data[model],
            'model': model
        })
    else:
        return render(request, 'headphones.html', {
            'error': 'Модель не найдена. Попробуйте: budslive, airpods, airpodspro, sony'
        })
