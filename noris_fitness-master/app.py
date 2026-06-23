from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Данные для слайдера
slides = [
    {
        'title': 'Йога в НОРИС!',
        'text': 'С 3 декабря открывается новое направление — йога! Корректируйте фигуру, работайте с энергетикой.',
        'date': '03.12.2024'
    },
    {
        'title': 'Поздравляем Михаила Николаева с победой!',
        'text': 'Наш тренер одержал победу на соревнованиях по гиревому спорту.',
        'date': '15.11.2024'
    },
    {
        'title': 'Подарочные сертификаты',
        'text': 'Лучший подарок — забота о здоровье! Сертификаты на любые услуги.',
        'date': '01.12.2024'
    }
]

# Преимущества клуба (с иконками)
advantages = [
    {'title': 'Квалифицированные тренеры', 'desc': 'Мастера спорта, опыт от 5 лет', 'icon': 'fa-user-tie'},
    {'title': 'Современное оборудование', 'desc': 'Новейшие тренажеры для всех групп мышц', 'icon': 'fa-dumbbell'},
    {'title': 'Удобное расположение', 'desc': 'Центр города, ул. Коммунистическая 84', 'icon': 'fa-map-marker-alt'},
    {'title': 'Гибкие абонементы', 'desc': 'Персональные, сплит-группы, безлимит', 'icon': 'fa-credit-card'},
    {'title': 'SPA-салон', 'desc': 'Восстановление и релакс после тренировок', 'icon': 'fa-spa'},
    {'title': 'Детский фитнес', 'desc': 'Занятия для детей от 7 до 16 лет', 'icon': 'fa-child'}
]

# Данные тренеров тренажерного зала
gym_trainers_data = [
    {
        'name': 'Николаев Михаил Владимирович',
        'photo': 'Nikolayev_Mikhail_Vladimirovich',
        'specialization': 'инструктор тренажерного зала',
        'experience': 'Опыт работы 8 лет',
        'in_noris': 'В НОРИСЕ 4 года',
        'education': 'ФГОУ ВПО «Уральский государственный университет физической культуры»',
        'achievements': 'Чемпион и многократный призер России по гиревому спорту',
        'speciality': 'Персональный тренер по фитнесу, ЛФК, составление индивидуальных программ'
    },
    {
        'name': 'Ефимов Максим',
        'photo': 'Efimov_Maxim',
        'specialization': 'инструктор тренажерного зала',
        'experience': 'Опыт работы 4 года',
        'in_noris': 'В НОРИСЕ 3 года',
        'education': 'ФГ БОУ ВО «Башкирский Государственный университет»',
        'achievements': 'Чемпион и призер России по гиревому спорту',
        'speciality': 'Персональный тренер по фитнесу, функциональный тренинг'
    },
    {
        'name': 'Зайнуллин Руслан',
        'photo': 'Ruslan_Zainullin',
        'specialization': 'инструктор тренажерного зала',
        'experience': 'Опыт работы 4 года',
        'in_noris': 'В НОРИСЕ 3 года',
        'education': 'ФГ БОУ ВО «Башкирский Государственный университет»',
        'achievements': 'Увлечение: хоккей (команда "Салават Юлаев")',
        'speciality': 'Персональный тренер по фитнесу, функциональный тренинг'
    },
    {
        'name': 'Ирина Прищепа',
        'photo': 'Irina_Prishchepa',
        'specialization': 'инструктор тренажерного зала',
        'experience': 'Опыт работы 6 лет',
        'in_noris': 'В НОРИСЕ 4 года',
        'education': 'Специалист по коррекции фигуры',
        'achievements': 'Инструктор тренажерного зала, групповых программ',
        'speciality': 'Составление индивидуальных программ занятий'
    }
]

# Данные тренеров фитнес-зала
fitness_trainers_data = [
    {
        'name': 'Огребова Наталья',
        'photo': 'Natalia_Ogrebova',
        'specialization': 'тренер групповых программ',
        'education': 'Стерлитамакский колледж строительства',
        'hobby': 'Хобби: спорт',
        'programs': 'Аэробика, степ, зумба'
    },
    {
        'name': 'Горшкова Алена',
        'photo': 'Gorshkova_Alena',
        'specialization': 'тренер групповых программ',
        'education': 'Профессиональный фитнес-инструктор',
        'hobby': 'Специалист по функциональному тренингу',
        'programs': 'Йога, пилатес, стретчинг'
    }
]

# Программы тренажерного зала
programs_data = [
    {'title': 'Силовой тренинг', 'desc': 'Специальные тренировки с гантелями, штангами. Длительность от 1 до 2,5 часов. Программа разрабатывается индивидуально.'},
    {'title': 'Петли TRX', 'desc': 'Тренажер представляет собой систему подвесных ремней, где весом является собственное тело. Подходит для любого уровня подготовки.'},
    {'title': 'Виброплатформа', 'desc': '10-15 минут заменяют полноценную 2 часовую тренировку. Рекомендуется для похудения и оздоровления.'},
    {'title': 'Функциональный тренинг (кроссфит)', 'desc': 'Специальные упражнения с высоким темпом. Развивает все группы мышц. Длительность от 30 минут до 1 часа.'},
    {'title': 'Тренинг для похудения', 'desc': 'Направлен на сжигание жира – "сушку" организма. Индивидуальная программа с учетом возраста и пола.'},
    {'title': 'Тренинг для подростков', 'desc': 'Направлен на общее оздоровление организма. Развивает мышечный каркас и укрепляет позвоночник. Длительность 45 минут.'},
    {'title': 'Тренинг 50+', 'desc': 'Специальные программы для людей до и после пенсионного возраста. Улучшение здоровья и замедление старения.'}
]

# Групповые программы
group_programs_list = [
    {'name': 'Группа Здоровья', 'desc': 'Физическая активность в пожилом возрасте. Улучшение подвижности суставов, сердечно-сосудистой системы.', 'time': '10:00-13:00'},
    {'name': 'Стретчинг', 'desc': 'Упражнения для растяжки мышц и связок. Тело становится гибким и подтянутым.', 'time': 'Пн/Ср/Пт 11:00'},
    {'name': 'Аэробика', 'desc': 'Комплекс упражнений под музыку. Интенсивное снижение веса.', 'time': 'Вт/Чт 18:00'},
    {'name': 'Степ-интервал', 'desc': 'Упражнения на степ-платформе. Сжигание калорий, развитие координации.', 'time': 'Пн/Ср 19:00'},
    {'name': 'Восточные танцы', 'desc': 'Belly Dance. Формирует координацию и улучшает осанку.', 'time': 'Ср 18:00'},
    {'name': 'Пилатес', 'desc': 'Развивает гибкость, укрепляет мышцы пресса и спины.', 'time': 'Пт 10:00'},
    {'name': 'Калланетика', 'desc': 'Статические упражнения. 1 час = 7 часам шейпинга.', 'time': 'Чт 19:00'},
    {'name': 'Боди-балет', 'desc': 'На основе классического балета. Осанка, гибкость, грациозность.', 'time': 'Вт 11:00'},
    {'name': 'Йога', 'desc': 'Оздоровление организма, восстановление энергии, гибкость позвоночника.', 'time': 'Пн/Ср 10:00, Сб 10:00'},
    {'name': 'Фитбол', 'desc': 'Упражнения на гимнастическом мяче. Тренировка сердца и вестибулярного аппарата.', 'time': 'Ср 12:00'},
    {'name': 'Зумба', 'desc': 'Танцевальная программа на латиноамериканских ритмах.', 'time': 'Чт 19:30'}
]

# Расписание
schedule_data = {
    'monday': ['10:00-11:00 | Йога (Наталья Огребова)', '12:00-13:00 | Степ-интервал (Алена Горшкова)', '18:00-19:00 | Группа здоровья', '19:30-20:30 | Пилатес'],
    'tuesday': ['10:00-11:00 | Стретчинг', '11:30-12:30 | Аэробика', '18:00-19:00 | Боди-балет', '19:30-20:30 | Калланетика'],
    'wednesday': ['10:00-11:00 | Йога', '12:00-13:00 | Фитбол', '18:00-19:00 | Восточные танцы', '19:30-20:30 | TRX'],
    'thursday': ['10:00-11:00 | Стретчинг', '11:30-12:30 | Зумба', '18:00-19:00 | Группа здоровья', '19:30-20:30 | Интервальный тренинг'],
    'friday': ['10:00-11:00 | Пилатес', '12:00-13:00 | Функциональный тренинг', '17:00-18:00 | Для подростков', '18:30-19:30 | Кроссфит'],
    'saturday': ['10:00-11:00 | Йога', '11:30-12:30 | Семейная тренировка', '13:00-14:00 | LBT'],
    'sunday': ['Выходной день']
}

# Прайс
price_data = {
    'personal': [('8 тренировок', '2650'), ('10 тренировок', '3200'), ('12 тренировок', '3600'), ('Разовое посещение', '360')],
    'split': [('8 тренировок', '2150'), ('10 тренировок', '2600'), ('12 тренировок', '2880'), ('Разовое посещение', '280')],
    'limitless': [('Неограниченное количество тренировок (1 месяц)', '2100')],
    'year_card': [('Годовая Клубная Карта', '15000')],
    'health_group': [('8 тренировок', '700')],
    'school': [('10 тренировок', '700')],
    'student': [('8 тренировок', '1000'), ('10 тренировок', '1150'), ('12 тренировок', '950'), ('Разовое посещение', '140')],
    'daytime': [('8 тренировок', '950'), ('10 тренировок', '1050'), ('12 тренировок', '1150'), ('Разовое посещение', '160')],
    'universal': [('8 тренировок', '1250'), ('10 тренировок', '1400'), ('12 тренировок', '1500'), ('Разовое посещение', '170')],
    'weekend': [('8 тренировок', '800'), ('Разовое посещение', '130')]
}

# Новости
news_data = [
    {'title': 'Поздравляем Михаила Николаева с победой!', 'date': '15.11.2024', 'text': 'Наш тренер одержал победу на Крытом чемпионате Приволжского федерального округа по пауэрлифтингу.'},
    {'title': 'Йога в Фитнес-центре НОРИС!', 'date': '03.12.2024', 'text': 'С 3 декабря открывается новое направление — йога!'},
    {'title': 'Подарочные сертификаты', 'date': '01.12.2024', 'text': 'Предлагаем подарочные сертификаты любого номинала.'}
]

# Отзывы
reviews_data = [
    {'name': 'Марина Маринина', 'text': 'Спасибо клубу "Норис" и тренеру Руслану! За год мой вес стал с 82 кг до 62 кг!', 'date': '15.10.2024'},
    {'name': 'Алексей Смирнов', 'text': 'Отличный тренажерный зал! Современное оборудование, приятная атмосфера.', 'date': '20.11.2024'},
    {'name': 'Екатерина Морозова', 'text': 'Хожу на групповые занятия по йоге и зумбе. Инструкторы профессионалы!', 'date': '01.12.2024'}
]

# ==================== МАРШРУТЫ ====================

@app.route('/')
def index():
    return render_template('index.html', advantages=advantages, slides=slides)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/team')
def team():
    return render_template('team.html', gym_trainers=gym_trainers_data, fitness_trainers=fitness_trainers_data)

@app.route('/documents')
def documents():
    return render_template('documents.html')

@app.route('/vacancies')
def vacancies():
    return render_template('vacancies.html')

@app.route('/personal-training')
def personal_training():
    return render_template('personal_training.html')

@app.route('/split-group')
def split_group():
    return render_template('split_group.html')

@app.route('/programs')
def programs():
    return render_template('programs.html', programs=programs_data)

@app.route('/sports-nutrition')
def sports_nutrition():
    return render_template('sports_nutrition.html')

@app.route('/trainers')
def trainers():
    return render_template('trainers.html', trainers=gym_trainers_data)

@app.route('/price')
def price():
    return render_template('price.html', price=price_data)

@app.route('/group-programs')
def group_programs():
    return render_template('group_programs.html', programs=group_programs_list)

@app.route('/individual-programs')
def individual_programs():
    return render_template('individual_programs.html')

@app.route('/fitness-instructors')
def fitness_instructors():
    return render_template('fitness_instructors.html', trainers=fitness_trainers_data)

@app.route('/fitness-programs')
def fitness_programs():
    return render_template('fitness_programs.html')

@app.route('/fitness-price')
def fitness_price():
    return render_template('fitness_price.html', price=price_data)

@app.route('/apparat-cosmetology')
def apparat_cosmetology():
    return render_template('apparat_cosmetology.html')

@app.route('/thalassotherapy')
def thalassotherapy():
    return render_template('thalassotherapy.html')

@app.route('/thermal-procedures')
def thermal_procedures():
    return render_template('thermal_procedures.html')

@app.route('/spa-programs')
def spa_programs():
    return render_template('spa_programs.html')

@app.route('/massage')
def massage():
    return render_template('massage.html')

@app.route('/news')
def news():
    return render_template('news.html', news=news_data)

@app.route('/contacts')
def contacts():
    return render_template('contacts.html')

@app.route('/reviews')
def reviews():
    return render_template('reviews.html', reviews=reviews_data)

@app.route('/schedule')
def schedule():
    return render_template('schedule.html', schedule=schedule_data)

@app.route('/club-card')
def club_card():
    return render_template('club_card.html')

@app.route('/health-group')
def health_group():
    return render_template('health_group.html')

@app.route('/submit_request', methods=['POST'])
def submit_request():
    name = request.form.get('name')
    phone = request.form.get('phone')
    message = request.form.get('message')
    print(f"Новая заявка: {name}, {phone}, {message}")
    return jsonify({'status': 'ok', 'message': 'Спасибо! Мы свяжемся с вами.'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5052)
