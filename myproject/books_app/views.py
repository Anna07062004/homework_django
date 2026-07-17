from django.shortcuts import render,  redirect
from django.http import HttpResponse

writers_data = {
    'hemingway': {
        'name': 'Эрнест Хемингуэй',
        'born': '1899',
        'died': '1961',
        'nationality': 'Американец',
        'books': ['Старик и море', 'Прощай, оружие!', 'По ком звонит колокол']
    },
    'shakespeare': {
        'name': 'Уильям Шекспир',
        'born': '1564',
        'died': '1616',
        'nationality': 'Англичанин',
        'books': ['Гамлет', 'Ромео и Джульетта', 'Макбет', 'Отелло']
    },
    'tolstoy': {
        'name': 'Лев Толстой',
        'born': '1828',
        'died': '1910',
        'nationality': 'Русский',
        'books': ['Война и мир', 'Анна Каренина', 'Воскресение']
    },
    'dostoevsky': {
        'name': 'Фёдор Достоевский',
        'born': '1821',
        'died': '1881',
        'nationality': 'Русский',
        'books': ['Преступление и наказание', 'Идиот', 'Братья Карамазовы']
    }
}


books_top = {
    1: {
        'title': 'Война и мир',
        'author': 'Лев Толстой',
        'year': 1869,
        'description': 'Великий роман-эпопея о жизни русского общества в эпоху Наполеоновских войн.'
    },
    2: {
        'title': 'Преступление и наказание',
        'author': 'Фёдор Достоевский',
        'year': 1866,
        'description': 'Психологический роман о преступлении и его последствиях.'
    },
    3: {
        'title': 'Старик и море',
        'author': 'Эрнест Хемингуэй',
        'year': 1952,
        'description': 'Повесть о старом рыбаке и его борьбе с гигантской рыбой.'
    },
    4: {
        'title': 'Гамлет',
        'author': 'Уильям Шекспир',
        'year': 1603,
        'description': 'Трагедия о датском принце, который жаждет мести.'
    },
    5: {
        'title': 'Анна Каренина',
        'author': 'Лев Толстой',
        'year': 1877,
        'description': 'Роман о трагической любви замужней женщины.'
    }
}

books_slugs = {
    'the_sea': 'Старик и море',
    'war_and_peace': 'Война и мир',
    'crime_and_punishment': 'Преступление и наказание',
    'hamlet': 'Гамлет',
    'anna_karenina': 'Анна Каренина'
}

books_by_year = {
    'hemingway': {
        1926: ['Вешние воды', 'Фиеста (И восходит солнце)'],
        1940: ['По ком звонит колокол'],
        1952: ['Старик и море']
    },
    'shakespeare': {
        1603: ['Гамлет'],
        1597: ['Ромео и Джульетта']
    },
    'tolstoy': {
        1869: ['Война и мир'],
        1877: ['Анна Каренина']
    }
}

def books_index(request):
    return render(request, 'books_index.html')

def writers(request):
    return render(request, 'writers.html', {'writers': writers_data})

def books(request):
    return render(request, 'books_top.html', {'books': books_top})


def writer_info(request, name):
    name_lower = name.lower()
    
    if name_lower in writers_data:
        return render(request, 'writer_info.html', {
            'writer': writers_data[name_lower],
            'name': name 
        })
    else:
        return redirect('writers')
    
def book_by_place(request, place):
    if place in books_top:
        return render(request, 'book_detail.html', {
            'book': books_top[place],
            'place': place
        })
    else:
        return redirect('books')
    
def book_by_slug(request, book_slug):
    if book_slug in books_slugs:
        book_title = books_slugs[book_slug]
        for place, book_data in books_top.items():
            if book_data['title'] == book_title:
                return render(request, 'book_detail.html', {
                    'book': book_data,
                    'place': place
                })
        return HttpResponse(f"<h1>{book_title}</h1><p>Информация о книге временно недоступна.</p>")
    else:
        return redirect('writer_info', name='Hemingway')
    
def books_by_year(request):
    writer = request.GET.get('writers')
    year = request.GET.get('year')
    
    if writer and year:
        writer_lower = writer.lower()
        try:
            year_int = int(year)
        except ValueError:
            return redirect('writers')
        
        if writer_lower in books_by_year:
            if year_int in books_by_year[writer_lower]:
                books_list = books_by_year[writer_lower][year_int]
                return render(request, 'books_by_year.html', {
                    'writer': writer,
                    'year': year_int,
                    'books': books_list,
                    'writer_lower': writer_lower
                })
    
    if writer and writer.lower() in writers_data:
        return redirect('writer_info', name=writer)
    else:
        return redirect('writers')