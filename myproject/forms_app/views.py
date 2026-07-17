from django.shortcuts import render
from django.http import HttpResponse
import datetime

def login_view(request):
    result = None
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        users = {
            'admin': {
                'password': 'admin123',
                'role': 'Администратор',
                'name': 'Иван Петров'
            },
            'user1': {
                'password': 'user123',
                'role': 'Пользователь',
                'name': 'Анна Смирнова'
            },
            'user2': {
                'password': 'qwerty',
                'role': 'Пользователь',
                'name': 'Алексей Иванов'
            }
        }
        
        if username in users and users[username]['password'] == password:
            result = {
                'success': True,
                'name': users[username]['name'],
                'role': users[username]['role']
            }
        else:
            result = {
                'success': False,
                'error': 'Неверный логин или пароль!'
            }
    
    return render(request, 'login.html', {'result': result})

def calculator(request):
    result = None
    
    if request.method == 'POST':
        numbers_input = request.POST.get('numbers', '').strip()
        operation = request.POST.get('operation')
        numbers_list = numbers_input.split()
        
        if len(numbers_list) >= 3:
            try:
                nums = [float(x) for x in numbers_list[:3]]
                
                if operation == 'min':
                    result = f"Минимум из {nums}: {min(nums)}"
                elif operation == 'max':
                    result = f"Максимум из {nums}: {max(nums)}"
                elif operation == 'avg':
                    avg = sum(nums) / len(nums)
                    result = f"Среднее арифметическое из {nums}: {avg:.2f}"
                else:
                    result = "Выберите операцию!"
            except ValueError:
                result = "Ошибка: введите корректные числа!"
        else:
            result = "Введите минимум 3 числа через пробел!"
    
    return render(request, 'calculator.html', {'result': result})

def register(request):
    user_data = None
    
    if request.method == 'POST':
        user_data = {
            'first_name': request.POST.get('first_name', ''),
            'last_name': request.POST.get('last_name', ''),
            'age': request.POST.get('age', ''),
            'email': request.POST.get('email', ''),
            'gender': request.POST.get('gender', ''),
            'address': request.POST.get('address', ''),
            'subscribe': request.POST.get('subscribe') == 'on'  # чек-бокс
        }
    
    return render(request, 'register.html', {'user_data': user_data})

def programmer_day(request):
    result = None
    
    if request.method == 'POST':
        year_input = request.POST.get('year', '')
        
        try:
            year = int(year_input)
            if 1 <= year <= 9999:
                date = datetime.date(year, 1, 1) + datetime.timedelta(days=255)
                weekdays = ['понедельник', 'вторник', 'среда', 'четверг', 'пятница', 'суббота', 'воскресенье']
                weekday_name = weekdays[date.weekday()]
                
                result = f"{date.day} {date.strftime('%B')} ({weekday_name})"
            
                months_ru = {
                    'January': 'января', 'February': 'февраля', 'March': 'марта',
                    'April': 'апреля', 'May': 'мая', 'June': 'июня',
                    'July': 'июля', 'August': 'августа', 'September': 'сентября',
                    'October': 'октября', 'November': 'ноября', 'December': 'декабря'
                }
                month_en = date.strftime('%B')
                month_ru = months_ru.get(month_en, month_en)
                result = f"{date.day} {month_ru} ({weekday_name})"
            else:
                result = "Ошибка: год должен быть от 1 до 9999!"
        except ValueError:
            result = "Ошибка: введите корректный год!"
    
    return render(request, 'programmer_day.html', {'result': result})
