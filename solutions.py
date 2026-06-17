# solutions.py — единый файл со всеми решениями
# Структура: m{модуль}_s{раздел}_{тема}_{задание}()

# ============================================================
# МОДУЛЬ 1: Управляющие конструкции Python. Циклы и условия
# ============================================================

# --- M1 / Раздел 1 / Тема 04: Переменные ---

def m1_s1_04_00():
    counter = 0
    without_days = 'Дней без кода на Python'

def m1_s1_04_01():
    counter = 0
    without_days = 'Дней без кода на Python'
    print(counter)

def m1_s1_04_02():
    counter = 0
    without_days = 'Дней без кода на Python'
    print(without_days, end=': ')
    print(counter)

# --- M1 / Раздел 1 / Тема 06: Арифметические операции ---

def m1_s1_06_00():
    x = 21
    y = 6
    result = (x // y) ** 2
    print(result)

def m1_s1_06_01():
    x = 34
    print(x % 2)

def m1_s1_06_02():
    desktop_users = 5402
    mobile_users = 1103
    mobile_users *= 2
    all_users = desktop_users + mobile_users
    desktop_share = desktop_users / all_users
    print(desktop_share)

def m1_s1_06_03():
    balance = 1000000
    balance -= 50000
    print(balance)

def m1_s1_06_04():
    price = 1300
    items = 100
    discount_percent = 20
    discount_price = price * (1 - discount_percent / 100)
    income = discount_price * items
    print(income)

# --- M1 / Раздел 2 / Тема 02: Типы данных ---

def m1_s2_02_00():
    user_name = 'Ваня'
    print(user_name)

def m1_s2_02_01():
    user_name = 'Ваня'
    print(type(user_name))

def m1_s2_02_02():
    piece_1 = 'Буря мглою небо кроет,'
    piece_2 = 'Вихри снежные крутя'
    poem = piece_1 + '\n' + piece_2
    print(poem)

# --- M1 / Раздел 2 / Тема 04: Преобразование типов ---

def m1_s2_04_00():
    percentage = 87.94
    percentage = int(percentage)
    print(type(percentage))

def m1_s2_04_01():
    price = '100'
    goods_count = 5
    total = int(price) * goods_count
    print(total)

def m1_s2_04_02():
    goods_count = 1
    not_empty_cart = bool(goods_count)
    print(not_empty_cart)

def m1_s2_04_03():
    price = '299.99'
    goods_count = 6
    total = float(price) * goods_count
    total_rub = int(total)
    print(total_rub)

# --- M1 / Раздел 2 / Тема 07: Строки ---

def m1_s2_07_00():
    stocks = 'В первую минуту торгов стоимость акций ООО «Крутая Компания» составила 100руб. за бумагу'
    stocks_length = len(stocks)
    print(stocks_length)

def m1_s2_07_01():
    stocks = 'В первую минуту торгов стоимость акций ООО «Крутая Компания» составила 100руб. за бумагу'
    first_s = stocks[0]
    print(first_s)

def m1_s2_07_02():
    stocks = 'В первую минуту торгов стоимость акций ООО «Крутая Компания» составила 100руб. за бумагу'
    last_s = stocks[-6:]
    print(last_s)

def m1_s2_07_03():
    stocks = 'В первую минуту торгов стоимость акций ООО «Крутая Компания» составила 100руб. за бумагу'
    company_name = stocks[stocks.find('«') + 1:stocks.find('»')]
    print(company_name)

def m1_s2_07_04():
    stocks = 'В первую минуту торгов стоимость акций ООО «Крутая Компания» составила 100руб. за бумагу'
    company_name = 'Крутая Компания'
    company_name_upper = company_name.upper()
    stocks_updated = stocks.replace(company_name, company_name_upper)
    print(stocks_updated)

def m1_s2_07_05():
    company_name = 'Очень Крутая Компания'
    price = 300
    stocks_text = f'Акции компании {company_name} стоят {price}руб.'
    print(stocks_text)

def m1_s2_07_06():
    url = 'https://market.yandex.ru/product--poleznaya-kniga/1823794852?sku=101967608420'
    sku_end = url[url.find('sku=') + 4:]
    print(sku_end)

def m1_s2_07_07():
    url = 'https://market.yandex.ru/product--poleznaya-kniga/1823794852?sku=101967608420'
    sku = url[url.find('sku=') + 4:]
    print(sku)

# --- M1 / Раздел 2 / Тема 09: Списки ---

def m1_s2_09_00():
    my_first_list = []

def m1_s2_09_01():
    my_first_list = []
    first_element = 1
    my_first_list.append(first_element)

def m1_s2_09_02():
    my_first_list = []
    first_element = 1
    my_first_list.append(first_element)
    full_list = my_first_list * 8
    print(full_list)

def m1_s2_09_03():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107]

def m1_s2_09_04():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107]
    levels_count = len(players_by_level)
    print('Количество уровней: ', levels_count)

def m1_s2_09_05():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107]
    first_level_players = players_by_level[0]
    last_level_players = players_by_level[-1]
    last_to_first_ratio = last_level_players / first_level_players
    print(last_to_first_ratio)

def m1_s2_09_06():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107]
    players_by_level.append(62)
    players_by_level.append(34)
    print(players_by_level)

def m1_s2_09_07():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107, 62, 34]
    players_mid_slice = players_by_level[2:7]
    print(players_mid_slice)

def m1_s2_09_08():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107, 62, 34]
    players_end_slice = players_by_level[7:]
    print(players_end_slice)

def m1_s2_09_09():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107]
    new_levels = [62, 34]
    players_by_level = players_by_level + new_levels
    print(players_by_level)

def m1_s2_09_10():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107]
    new_levels = [62, 34]
    players_by_level.extend(new_levels)
    print(players_by_level)

def m1_s2_09_11():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107, 62, 34]
    top_levels = []
    top_levels.append(players_by_level[0])
    top_levels.append(players_by_level[1])
    top_levels.append(players_by_level[-2])
    top_levels.append(players_by_level[-1])
    print(top_levels)

def m1_s2_09_12():
    players_by_level = [800, 600, 450, 338, 253, 190, 142, 107]
    players_by_level.remove(800)
    print(players_by_level)

# --- M1 / Раздел 3 / Тема 02: Логика ---

def m1_s3_02_00():
    age = -15
    print(age >= 0)

def m1_s3_02_01():
    catalog_title = 'эскалатор'
    print(catalog_title == catalog_title.lower())

def m1_s3_02_02():
    user_costs = [419, 445, 385, 561, 434, 445, 371, 423, 410, 373, 386]
    print(len(user_costs) >= 15)

def m1_s3_02_03():
    users = [1359, 1674]
    buyers = [334, 510]
    print(buyers[1] / users[1] > buyers[0] / users[0])

# --- M1 / Раздел 3 / Тема 04: Сложные логические выражения ---

def m1_s3_04_00():
    x = 1539
    print((1100 <= x <= 1400) or (1700 <= x <= 1900))

def m1_s3_04_01():
    age = 62
    gender = 'жен'
    print((gender == 'жен' and age >= 60) or (gender != 'жен' and age >= 65))

def m1_s3_04_02():
    segments = ['Новосибирск', 'Академгородок']
    users = [3564, 547]
    orders = [962, 175]
    print(orders[0] / users[0] >= 0.25 and orders[1] / users[1] >= 0.31)

def m1_s3_04_03():
    print(25 - 10 > 15 and 10 - 5 > 10 or 5 + 15 <= 20)

# --- M1 / Раздел 3 / Тема 07: Условная конструкция ---

def m1_s3_07_00():
    movie_rating = 8.73
    if movie_rating >= 8.5:
        print('Отличная оценка')

def m1_s3_07_01():
    movie_info = ['Бойцовский клуб', 'США', 1999, 'триллер, драма, криминал', 139, 8.644]
    if movie_info[2] > 2000:
        print('Да')

def m1_s3_07_02():
    movie_info = ['Криминальное чтиво', 'США', 1994, 'триллер, комедия, криминал', 154, 8.619]
    if movie_info[1] == 'США':
        print('Американский фильм')

# --- M1 / Раздел 3 / Тема 09: Дополнительные ветки кода ---

def m1_s3_09_00():
    movie_info = ['Хороший, плохой, злой', 'Италия', 1966, 'вестерн', 178, 8.521]
    if movie_info[5] >= 8.5:
        print('Рекомендуем к просмотру')
    else:
        print('Не рекомендуем')

def m1_s3_09_01():
    movie_info = ['Сталкер', 'СССР', 1979, 'фантастика, драма, детектив', 163, 8.083]
    rating = movie_info[5]
    if rating >= 9:
        rating_category = 'шедевр'
    elif rating >= 8:
        rating_category = 'отличный фильм'
    elif rating >= 7:
        rating_category = 'хороший фильм'
    else:
        rating_category = 'стоит посмотреть'
    print(rating_category)

# --- M1 / Раздел 4 / Тема 02: Циклы ---

def m1_s4_02_00():
    duration_list = [142, 175, 152, 195]
    for d in duration_list:
        print(d)

def m1_s4_02_01():
    movie_info = ['Хороший, плохой, злой', 'Италия', 1966, 'вестерн', 178, 8.521]
    for item in movie_info:
        print(item)

# --- M1 / Раздел 4 / Тема 04: Перебор ---

def m1_s4_04_00():
    prices = [150, 175, 135, 199]
    for price in prices:
        print(price)

def m1_s4_04_01():
    participants = ['Вегард Ульванг', 'Бьёрн Дели', 'Терье Лангли', 'Марко Альбарелло',
                    'Эрлинг Евне', 'Кристер Майбекк', 'Никлас Юнссон']
    for p in participants:
        print(p)

def m1_s4_04_02():
    participants = ['Вегард Ульванг', 'Бьёрн Дели', 'Терье Лангли', 'Марко Альбарелло',
                    'Эрлинг Евне', 'Кристер Майбекк', 'Никлас Юнссон']
    for i in range(len(participants)):
        print(i, participants[i])

def m1_s4_04_03():
    temperature = [-77, -83, -43, 7, 65, 119, 162, 147, 104, 39, -5, -56]
    for i in range(len(temperature)):
        temperature[i] = temperature[i] / 10
    print(temperature)

# --- M1 / Раздел 4 / Тема 06: Циклы и строки ---

def m1_s4_06_00():
    text = 'Фанера ФК 4 мм, размер 1525х1525 мм, сорт 3/4, инв.н. 354228, 5 шт.'
    number = ''
    for i in range(len(text) - 13, len(text) - 7):
        number += text[i]
    print(number)

def m1_s4_06_01():
    addresses = ['164200, г. Няндома, Няндомский р-н, Архангельская обл.',
                 '184703, пгт. Умба, Терский р-н, Мурманская обл.',
                 '601010, г. Киржач, Киржачский р-н, Владимирская обл.']
    indexes = []
    for addr in addresses:
        indexes.append(addr[:6])
    print(indexes)


# ============================================================
# МОДУЛЬ 2: Продвинутые концепции. Функции и модули
# ============================================================

# --- M2 / Раздел 1 / Тема 04: Циклы и списки ---

def m2_s1_04_00():
    concerts = [915, 829, 988, 681, 866, 818, 1034]
    for c in concerts:
        print(c)

def m2_s1_04_01():
    concerts = [915, 829, 988, 681, 866, 818, 1034]
    users = [880, 814, 968, 667, 816, 770, 1022]
    total_concerts = sum(concerts)
    total_users = sum(users)
    concerts_per_user = total_concerts / total_users
    print(total_concerts, total_users, concerts_per_user)

def m2_s1_04_02():
    concerts = [915, 829, 988, 681, 866, 818, 1034]
    max_value = max(concerts)
    min_value = min(concerts)
    day_count = len(concerts)
    print(max_value, min_value, day_count)

def m2_s1_04_03():
    number = 10
    fact = 1
    for i in range(1, number + 1):
        fact *= i
    print(fact)

# --- M2 / Раздел 1 / Тема 05: Циклы с генераторами ---

def m2_s1_05_00():
    prices = [850, 700, 95000, 120000, 890, 990, 1150]
    expensive = [p for p in prices if p > 10000]
    print(expensive)

def m2_s1_05_01():
    costs = [15730, 18500, 11150, 35050, 49630]
    avg = sum(costs) / len(costs)
    above_avg = [c for c in costs if c > avg]
    print(above_avg)

def m2_s1_05_02():
    costs = [15730, 18500, 11150, 35050, 49630]
    sources = ['Source_A', 'Source_B', 'Source_C', 'Source_D', 'Source_E']
    result = [(s, c) for s, c in zip(sources, costs)]
    print(result)

def m2_s1_05_03():
    costs = [6006, 5574, 4184, 6097, 4104, 4795, 2042, 7728]
    orders = [7, 6, 4, 7, 4, 5, 2, 8]
    users = ['002521', '015531', '000137', '008995', '000874', '002254', '000755', '011539']
    list_of_users = []
    for user, cost, order in zip(users, costs, orders):
        if cost / order > 1000:
            list_of_users.append(user)
    print(list_of_users)

# --- M2 / Раздел 1 / Тема 06: Циклы while ---

def m2_s1_06_00():
    i = 0
    while i < 5:
        print(i)
        i += 1

def m2_s1_06_01():
    first_cost = 75000
    total = 0
    week_count = 1
    total += first_cost
    while total < 1000000:
        first_cost *= 2
        total += first_cost
        week_count += 1
    print(week_count)

# --- M2 / Раздел 2 / Тема 05: Библиотеки ---

def m2_s2_05_00():
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    start = 0
    finish = 1000
    x_values = np.arange(start, finish, 1)
    y_values = np.random.normal(size=1000)
    plt.plot(x_values, y_values)
    sns.displot(y_values)

def m2_s2_05_01():
    import math as lib_for_easy_calculate
    import numpy as lib_for_num
    import matplotlib.pyplot as lib_for_visual
    start = -lib_for_easy_calculate.pi
    finish = lib_for_easy_calculate.pi
    x_values = lib_for_num.arange(start, finish + 0.1, 0.1)
    y_values = []
    for i in x_values:
        y_values.append(lib_for_easy_calculate.sin(i))
    lib_for_visual.plot(x_values, y_values)
    lib_for_visual.show()

def m2_s2_05_02():
    import math as A
    import numpy as BB
    import matplotlib.pyplot as CCC
    line1, line2, line3, line4, line5, line6, line7 = [], [], [], [], [], [], []
    numbers = BB.arange(1, 100, 1)
    for n in numbers:
        line1.append(A.pow(2, n))
        line2.append(n)
        line3.append(1)
        line4.append(n * A.log(n))
        line5.append(A.pow(n, 2))
        line6.append(A.factorial(int(n)))
    line7 = BB.log(numbers)
    CCC.plot(line1, label="O(2^n)")
    CCC.plot(line2, label="O(n)")
    CCC.plot(line3, label="O(const)")
    CCC.plot(line4, label="O(n*log(n))")
    CCC.plot(line5, label="O(n^2)")
    CCC.plot(line6, label="O(n!)")
    CCC.plot(line7, label="O(log(n))")
    CCC.ylim(0, 1000)
    CCC.legend(loc="upper right")
    CCC.title('Сложность алгоритмов')
    CCC.xlabel('количество элементов')
    CCC.ylabel('количество операций')
    CCC.grid(axis='y')
    CCC.show()

def m2_s2_05_03():
    import numpy
    import sklearn
    import pandas
    import scipy
    print(numpy.__version__)
    print(sklearn.__version__)
    print(pandas.__version__)
    print(scipy.__version__)

# --- M2 / Раздел 2 / Тема 08: Встроенные функции ---

def m2_s2_08_00():
    import math
    diams = [24, 30, 35, 40]
    prices = [550, 690, 800, 1100]
    result_list = []
    for i in range(4):
        d = diams[i]
        price = prices[i]
        radius = d / 2
        s = math.pi * radius ** 2
        result = price / s
        result_list.append(result)
    optimal_result = min(result_list)
    optimal_diam = diams[result_list.index(optimal_result)]
    print('Наиболее выгодный вариант - пицца с диаметром', optimal_diam, 'см')

def m2_s2_08_01():
    import math
    best_d = 35
    best_d_price = 800
    employees = 40
    total_square = employees * 480
    best_radius = best_d / 2
    s = math.pi * best_radius ** 2
    count = round(total_square / s + 0.5, 0)
    total_price = int(count) * best_d_price
    print('всего нужно заказать', int(count), 'штук, диаметром', best_d, 'см')
    print('cуммарная стоимость заказа:', total_price)

def m2_s2_08_02():
    import numpy as np
    import matplotlib.pyplot as plt
    dec_19 = [-2.11, -3.68, -2.15, -1.94, 1.41, 1.73, 1.16, 1.3, 3.39, 3.54, 2.06, 1.65, 1.26,
              -0.05, -0.12, 1.98, 2.4, 2.74, 4.68, 0.89, 1.26, 2.38, 4.6, 4.85, 0.41, -0.2,
              -0.65, -1.5, -3.45, -2.9, 0.95]
    dec_20 = [-0.92, -2.96, -6.32, -4.39, -4.59, -5.9, -7.22, -8.31, -9.18, -8.89, -7.34, -8.94,
              -6.22, -5.19, -4.35, -3.16, 0.5, -0.1, -2.09, -0.98, 1.32, -1.24, -3.49, -5.45,
              -3.45, -1.12, -4.92, -7.12, -7.01, -3.59, -2.42]
    dec_21 = [-3.02, -4.15, 1.16, -2.36, -3.11, -4.81, -1.91, -5.59, -9.72, -13.92, -14.94, -8.64,
              -2.64, -2.91, -2.09, 0.02, 0.78, -1.3, -1.35, -8.38, -16.48, -20.81, -13.99, -9.94,
              -10.62, -8.68, -10.81, -9.2, -13.6, -10.51, -4.99]
    dec_22 = [-10.85, -11.2, -10.54, -8.61, -9.24, -7.01, -8.11, -7.58, -3.94, -2.46, -0.87, 2.35,
              0.95, -3.96, -5.11, -3.56, -4.55, -5.56, -6.24, -5.72, -5.08, 0.88, 1.56, 1.84,
              -2.6, -4.34, -4.81, -1.39, -1.99, -0.11, 1.12]
    dec_23 = [-3.85, -4.18, -5.21, -7.06, -9.88, -9.65, -10.69, -12.72, -14.29, -11.89, -7.78, -6.86,
              -10.45, -10.7, -8.15, -7.14, -1.46, 0.61, 2.34, 3.31, 1.2, 0.72, 1.56, -0.22,
              -0.62, -0.22, -2.8, -4.1, -1.25, -0.2, 0.1]
    lists = [dec_19, dec_20, dec_21, dec_22, dec_23]
    year_list = ['2019', '2020', '2021', '2022', '2023']
    list_max = []
    list_min = []
    list_mean = []
    for i in lists:
        max_temp = max(i)
        min_temp = min(i)
        mean_temp = sum(i) / len(i)
        list_max.append(max_temp)
        list_min.append(min_temp)
        list_mean.append(mean_temp)
    plt.plot(year_list, list_max, 'ro', linestyle='dashed', label='max')
    plt.plot(year_list, list_mean, 'go', linestyle='dashed', label='mean')
    plt.plot(year_list, list_min, 'bo', linestyle='dashed', label='min')
    plt.grid()
    plt.title('Cтатистика тeмпературы, 2019-2023, декабрь. Москва, ВДНХ.')
    plt.legend()
    plt.show()

def m2_s2_08_03():
    sort_1 = [84, 85, 144, 142, 65, 111, 103, 80, 101, 136]
    sort_2 = [68, 124, 70, 90, 141, 95, 59, 109, 96, 145]
    sort_3 = [61, 96, 142, 106, 138, 136, 77, 102, 75, 108]
    total_sort_1 = sum(sort_1)
    total_sort_2 = sum(sort_2)
    total_sort_3 = sum(sort_3)
    total_results = [total_sort_1, total_sort_2, total_sort_3]
    min_total = min(total_results)
    max_total = max(total_results)
    result = max_total - min_total
    print('Разность наиболее урожайного и наименее урожайного сорта:', result, 'кг')

def m2_s2_08_04():
    user_full_name = [('Иван', 'Иванов'), ('Jane', 'Dou'), ('К@рри', '0строе'),
                      ('Волк', ''), ('2024', 'год'), ('فارسی', 'Фарси')]
    for i, (user_name, user_surname) in enumerate(user_full_name):
        i += 1
        if not user_name.isalpha():
            print(i, 'Имя должно состоять только из букв')
        elif not user_surname.isalpha():
            print(i, 'Фамилия должна состоять только из букв')
        else:
            print(i, user_name, user_surname + ', добро пожаловать на сайт издательства "Кот_&_Код"! 🐈‍⬛')

def m2_s2_08_05():
    test_list = [492357816, 'qry135', "1!!gnikathtaerB er'uoY", 'зфыыцщкв']
    for i in range(len(test_list)):
        print(i + 1, end=" ")
        password = str(test_list.pop())
        if len(password) < 8 or password.isalpha() or password.isdigit():
            print(f"❌\t{password}")
            print('\tМинимальная длина пароля 8 символов')
            print('\tПароль должен состоять из букв и минимум одной цифры или спецсимвола')
        else:
            reverse_input = reversed(password)
            password_reverse = ''.join(str(element) for element in reverse_input)
            print('✅\tЗашифрованный пароль:', password_reverse)

def m2_s2_08_06():
    import random, string
    user_name = str('Оксана')
    promo = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    print(user_name + ', поздравляем с регистрацией!')
    print('В честь этого дарим промокод:', promo, 'на скидку 15% при первом заказе.')

# --- M2 / Раздел 3 / Тема 04: Пользовательские функции ---

def m2_s3_04_00():
    main_manager = "Елена Смирнова, Гуру Креативных Решений"

    def gratitude_letter(client=None, manager=None):
        text = '''Subject: Благодарим за выбор нашей компании «Ненавязчивые услуги»\n
             Уважаемый {client},\n
             Мы ценим ваше доверие и стремимся предоставить вам выдающийся сервис.
             Ваша поддержка важна для нас.
             Мы с нетерпением ждём продолжения нашей успешной работы.\n
             С наилучшими пожеланиями,
             {manager}'''
        print(text.format(client=client, manager=manager))

    gratitude_letter(client='Иван', manager=main_manager)

def m2_s3_04_01():
    def price_sum_with_gifts(prices_list):
        return sum(prices_list)
    print(price_sum_with_gifts([11, 9, 7]))

def m2_s3_04_02():
    def price_sum_with_gifts(prices_list):
        total_sum = 0
        for price in prices_list:
            total_sum += price
        return total_sum
    print(price_sum_with_gifts([11, 9, 7]))

def m2_s3_04_03():
    def alarm_check(timecode):
        break_book = ['Sun', 'Sat']
        alarm_book = ["09:00", "12:00", "18:00"]

        def alarm_book_check(book):
            flag = False
            for entry in book:
                if timecode.find(entry) != -1:
                    flag = True
            return flag

        if alarm_book_check(break_book):
            print(timecode, "Выходной, будильник отключён")
        elif alarm_book_check(alarm_book):
            print(timecode, "\a Будильник сработал")
        else:
            print(timecode, "Нет события")

    alarm_check("Mon, 09:00")
    alarm_check("Sun, 12:00")
    alarm_check("Wed, 15:00")

# --- M2 / Раздел 4 / Тема 02: Пример простой функции ---

def m2_s4_02_00():
    def count_products_needed(guests):
        return guests * 3
    print(count_products_needed(15))

def m2_s4_02_01():
    def calculate_cups_and_plates(guests):
        cups = guests * 2
        plates = guests * 3
        return cups, plates
    print(calculate_cups_and_plates(15))

def m2_s4_02_02():
    def pizza_count(pepperoni, margherita, hawaiian, seafood, discount):
        total_slices = pepperoni + margherita + hawaiian + seafood
        price_pepperoni = pepperoni * 10
        price_margherita = margherita * 8
        price_hawaiian = hawaiian * 12
        price_seafood = seafood * 15
        total_price = price_pepperoni + price_margherita + price_hawaiian + price_seafood
        total_with_discount = total_price - (total_price * discount / 100)
        return total_slices, total_with_discount
    print(pizza_count(6, 8, 10, 6, 17))

# --- M2 / Раздел 4 / Тема 03: Комбинирование функций и методов ---

def m2_s4_03_00():
    def total_cost(a):
        return sum(a)

def m2_s4_03_01():
    def most_expensive_item(a):
        return max(a)

def m2_s4_03_02():
    purchases = [7_000, 14_000, 9_000, 70_000, 3_000]

    def total_cost(items):
        return sum(items)

    def most_expensive_item(items):
        return max(items)

    def percentage_of_expensive_purchase(purchases_list):
        total = total_cost(purchases_list)
        most_expensive = most_expensive_item(purchases_list)
        percentage = ((most_expensive / total) * 100)
        return f"{percentage}%"

    print("Самая дорогая покупка составляет от общей стоимости:",
          percentage_of_expensive_purchase(purchases))

def m2_s4_03_03():
    purchases = [7_000, 14_000, 9_000, 70_000, 3_000]

    def display_purchase_statistics(purchases_list):
        total = sum(purchases_list)
        most_expensive = max(purchases_list)
        percentage = round((most_expensive / total) * 100, 2)
        print(f'Общая стоимость покупок: {total}')
        print(f'Самая дорогая покупка: {most_expensive}')
        print(f'Процент самой дорогой покупки от общей стоимости: {percentage}%')

    display_purchase_statistics(purchases)

# --- M2 / Раздел 4 / Тема 04: Примеры создания функций ---

def m2_s4_04_00():
    def estimate_budget(accommodation, food, excursions, souvenirs, vacation_duration):
        total_budget = accommodation + food + excursions + souvenirs
        daily_average_budget = total_budget / vacation_duration
        return total_budget, daily_average_budget

    total, daily = estimate_budget(500, 200, 300, 100, 10)
    print("Общий бюджет:", total)
    print("Средний дневной бюджет:", daily)

def m2_s4_04_01():
    def trip_time_and_fuel(distance, speed, fuel_per_100km):
        time = distance / speed
        fuel_consumption = (distance / 100) * fuel_per_100km
        return time, round(fuel_consumption, 2)

def m2_s4_04_02():
    def calculate_nutrition(proteins, fats, carbs):
        total_calories = proteins * 4 + fats * 9 + carbs * 4
        total_nutrients = proteins + fats + carbs
        protein_percent = (proteins / total_nutrients) * 100
        fat_percent = (fats / total_nutrients) * 100
        carb_percent = (carbs / total_nutrients) * 100
        return total_calories, protein_percent, fat_percent, carb_percent

def m2_s4_04_03():
    def convert_currency(amount, exchange_rate, commission_rate):
        converted_amount = amount * exchange_rate
        commission = converted_amount * commission_rate
        final_amount = converted_amount - commission
        return final_amount, commission

# --- M2 / Раздел 4 / Тема 06: Создание функций с циклом ---

def m2_s4_06_00():
    purchases = [7000, 14000, 9000, 70000, 3000]
    def total_cost(prices):
        total_sum = 0
        for price in prices:
            total_sum += price
        return total_sum
    print(total_cost(purchases))

def m2_s4_06_01():
    def apply_discount_to_prices(prices, discount_percent):
        discounted_prices = []
        for price in prices:
            discounted_price = price * (1 - discount_percent / 100)
            discounted_prices.append(discounted_price)
        return discounted_prices

def m2_s4_06_02():
    def accumulation_time(initial_amount, goal, interest_rate):
        years = 0
        while initial_amount < goal:
            initial_amount += initial_amount * (interest_rate / 100)
            years += 1
        return years


# ============================================================
# МОДУЛЬ 3: Работа с данными в Python, основы Pandas
# ============================================================

# --- M3 / Раздел 1 / Тема 02: Словари ---

def m3_s1_02_00():
    arts_dict = {'Звёздная ночь': 'Ван Гог Винсент', 'Крик': 'Мунк Эдвард',
                 'Неизвестная': 'Крамской Иван', 'Итальянский полдень': 'Брюллов Карл',
                 'Рожь': 'Шишкин Иван'}
    print(arts_dict)

def m3_s1_02_01():
    arts_dict = {'Звёздная ночь': 'Ван Гог Винсент', 'Крик': 'Мунк Эдвард',
                 'Неизвестная': 'Крамской Иван', 'Итальянский полдень': 'Брюллов Карл',
                 'Рожь': 'Шишкин Иван'}
    arts_dict['Девятый вал'] = 'Айвазовский Иван'
    print(arts_dict)

def m3_s1_02_02():
    arts_dict = {'Звёздная ночь': 'Ван Гог Винсент', 'Крик': 'Мунк Эдвард',
                 'Неизвестная': 'Крамской Иван', 'Итальянский полдень': 'Брюллов Карл',
                 'Рожь': 'Шишкин Иван', 'Девятый вал': 'Айвазовский Иван'}

    def art_check(art):
        if art in arts_dict:
            print(arts_dict[art])
        else:
            print('not found')

    art_check('Девятый вал')
    art_check('Рожь')
    art_check('Среди волн')

def m3_s1_02_03():
    arts_dict = {
        'Звёздная ночь': {'authour': 'Ван Гог Винсент', 'year': 1889},
        'Крик': {'authour': 'Мунк Эдвард', 'year': 1910},
        'Неизвестная': {'authour': 'Крамской Иван', 'year': 1883},
        'Итальянский полдень': {'authour': 'Брюллов Карл', 'year': 1827},
        'Рожь': {'authour': 'Шишкин Иван', 'year': 1878},
        'Девятый вал': {'authour': 'Айвазовский Иван', 'year': 1850}
    }
    oldest_art = min(arts_dict, key=lambda k: arts_dict[k]['year'])
    year = arts_dict[oldest_art]['year']
    print(oldest_art, year)

# --- M3 / Раздел 2 / Тема 04: DataFrame ---

def m3_s2_04_00():
    import pandas as pd
    df = pd.DataFrame()
    print(df)

def m3_s2_04_01():
    import pandas as pd
    df = pd.DataFrame(columns=['имя', 'год рождения'])
    print(df)

def m3_s2_04_02():
    import pandas as pd
    names = ['Вася', 'Петя', 'Таня', 'Маша']
    years = [1996, 2001, 1998, 1997]
    df = pd.DataFrame(columns=['имя', 'год рождения'])
    df['имя'] = names
    df['год рождения'] = years
    print(df)

def m3_s2_04_03():
    import pandas as pd
    data = {'имя': ['Вася', 'Петя', 'Таня', 'Маша'], 'год рождения': [1996, 2001, 1998, 1997]}
    df = pd.DataFrame(data)
    print(df)

def m3_s2_04_04():
    import pandas as pd
    data = [['Вася', 1996], ['Петя', 2001], ['Таня', 1998], ['Маша', 1997]]
    df = pd.DataFrame(data, columns=['имя', 'год рождения'])
    print(df)

def m3_s2_04_05():
    import pandas as pd
    data = {'имя': ['Вася', 'Петя', 'Таня', 'Маша'], 'год рождения': [1996, 2001, 1998, 1997]}
    df = pd.DataFrame(data)
    print(df)

# --- M3 / Раздел 2 / Тема 06: Загрузка CSV ---

def m3_s2_06_00():
    import pandas as pd
    df = pd.read_csv('/datasets/orders_shop_items.csv')
    print(df)

def m3_s2_06_01():
    import pandas as pd
    df = pd.read_csv('/datasets/orders_shop_items.csv')
    print(df.head(10))

def m3_s2_06_02():
    import pandas as pd
    df = pd.read_csv('/datasets/orders_shop_items.csv')
    print(df.tail(10))

def m3_s2_06_03():
    import pandas as pd
    df = pd.read_csv('/datasets/orders_shop_items.csv')
    print(df.sample())

def m3_s2_06_04():
    import pandas as pd
    df = pd.read_csv('/datasets/orders_shop_items.csv')
    print(len(df))

def m3_s2_06_05():
    import pandas as pd
    df = pd.read_csv('/datasets/orders_shop_items.csv')
    print(df.info())

# --- M3 / Раздел 3 / Тема 03: Фильтрация столбцов ---

def m3_s3_03_00():
    import pandas as pd
    orders = pd.read_csv('/datasets/orders_shop_rel.csv')
    print(orders.head())

def m3_s3_03_01():
    import pandas as pd
    orders = pd.read_csv('/datasets/orders_shop_rel.csv')
    print(orders.columns)

def m3_s3_03_02():
    import pandas as pd
    orders = pd.read_csv('/datasets/orders_shop_rel.csv')

def m3_s3_03_03():
    import pandas as pd
    orders = pd.read_csv('/datasets/orders_shop_rel.csv', index_col='Unnamed: 0')
    clients = orders[['client_id', 'name']]
    print(clients)

def m3_s3_03_04():
    import pandas as pd
    orders = pd.read_csv('/datasets/orders_shop_rel.csv', index_col='Unnamed: 0')
    orders = orders.drop(columns=[c for c in orders.columns if 'Unnamed' in c], errors='ignore')
    print(orders.columns)

# --- M3 / Раздел 3 / Тема 09: loc/iloc ---

def m3_s3_09_00():
    import pandas as pd
    items = pd.read_csv('/datasets/orders_shop_items.csv')
    sorted_df = items.sort_values('orders', ascending=False)
    sorted_df = sorted_df.reset_index(drop=True)
    top_10_items = sorted_df.loc[:9, ['category', 'item_name', 'orders']]
    print(top_10_items)

def m3_s3_09_01():
    import pandas as pd
    items = pd.read_csv('/datasets/orders_shop_items.csv')
    print(items.iloc[0])

# --- M3 / Раздел 4 / Тема 03: Названия столбцов ---

def m3_s4_03_00():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    print(music_df.columns)
    print(3)

def m3_s4_03_01():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    new_columns = ['user_id', 'total_play', 'artist_name', 'genre', 'track']
    music_df.columns = new_columns
    print(music_df.columns)

def m3_s4_03_02():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    new_columns = {col: col.strip().replace(' ', '_').lower() for col in music_df.columns}
    music_df = music_df.rename(columns=new_columns)
    print(music_df.columns)

def m3_s4_03_03():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    music_df.columns = music_df.columns.str.strip().str.replace(' ', '_').str.lower()
    print(music_df.columns)

# --- M3 / Раздел 4 / Тема 05: Изменение данных ---

def m3_s4_05_00():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    music_df.columns = music_df.columns.str.strip().str.replace(' ', '_').str.lower()
    music_df['genre'] = music_df['genre'].replace('k-pop', 'kpop')
    kpop = music_df[music_df['genre'] == 'kpop']
    print(len(kpop))

def m3_s4_05_01():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    music_df.columns = music_df.columns.str.strip().str.replace(' ', '_').str.lower()
    new_genres = {'k-pop': 'kpop', 'hip-hop': 'hiphop', 'r&b': 'rnb'}
    music_df['genre'] = music_df['genre'].replace(new_genres)
    print(len(music_df[music_df['genre'] == 'kpop']))

def m3_s4_05_02():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    music_df.columns = music_df.columns.str.strip().str.replace(' ', '_').str.lower()
    music_df['is_popular'] = music_df['total_play'] > 1000
    popular = music_df[music_df['is_popular'] == True]
    print(len(popular))

def m3_s4_05_03():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    music_df.columns = music_df.columns.str.strip().str.replace(' ', '_').str.lower()
    music_df['is_popular'] = music_df['total_play'] > 1000
    music_genres = ['pop', 'rock', 'jazz']
    index_mask = music_df['genre'].isin(music_genres)
    music_df.loc[index_mask, 'is_popular'] = True
    popular = music_df[music_df['is_popular'] == True]
    print(len(popular))

def m3_s4_05_04():
    import pandas as pd
    music_df = pd.read_csv('/datasets/music_log.csv')
    music_df.columns = music_df.columns.str.strip().str.replace(' ', '_').str.lower()
    music_df.loc[music_df['genre'] == 'avantgarde', 'total_play'] = \
        music_df.loc[music_df['genre'] == 'avantgarde', 'total_play'].clip(upper=1000)
    print(len(music_df[(music_df['genre'] == 'avantgarde') & (music_df['total_play'] > 1000)]))

# --- M3 / Раздел 5 / Тема 02: Типы данных в pandas ---

def m3_s5_02_00():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    print(df.dtypes)
    print(df.head())

def m3_s5_02_01():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    print('Данные с типами int64 и float64:')
    print(df.select_dtypes(include=['int64', 'float64']).head())
    print('Данные с типом object:')
    print(df.select_dtypes(include=['object']).head())

def m3_s5_02_02():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    columns = ['last_price', 'floors_total', 'balcony', 'days_exposition']
    df[columns] = df[columns].astype(float)
    print(df.dtypes)

def m3_s5_02_03():
    import pandas as pd
    df = pd.DataFrame({
        'id': ['0001274', '0001023', '0002484', '0000981', '0001127'],
        'price': ['739', '540', '1500', 'нет_данных', '439'],
        'quantity': ['14', '13', 'нет_данных', 'нет_данных', '10']
    })
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    print(df.info())

# --- M3 / Раздел 5 / Тема 05: Работа с датами ---

def m3_s5_05_00():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    df['first_day_exposition'] = pd.to_datetime(df['first_day_exposition'])
    print('Тип данных столбца first_day_exposition:', df['first_day_exposition'].dtype)
    min_date = df['first_day_exposition'].min()
    max_date = df['first_day_exposition'].max()
    print('Минимальная дата публикации объявления:', min_date)
    print('Максимальная дата публикации объявления:', max_date)

def m3_s5_05_01():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    df['first_day_exposition'] = pd.to_datetime(df['first_day_exposition'])
    df['fde_date'] = df['first_day_exposition'].dt.date
    df['fde_month'] = df['first_day_exposition'].dt.month
    df['fde_year'] = df['first_day_exposition'].dt.year
    print('Количество объявлений по годам')
    print(df['fde_year'].value_counts())
    top_year = df['fde_year'].value_counts().idxmin()
    print(f'Количество объявлений по месяцам для наименее популярного года - {top_year}')
    print(df[df['fde_year'] == top_year]['fde_month'].value_counts())

def m3_s5_05_02():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    df['first_day_exposition'] = pd.to_datetime(df['first_day_exposition'])
    df['week_day'] = df['first_day_exposition'].dt.day_name()
    result = df['week_day'].value_counts()
    print('Распределение объявлений по дням недели:')
    print(result)
    total_amount = len(df)
    weekend_amount = len(df[df['week_day'].isin(['Saturday', 'Sunday'])])
    share = weekend_amount / total_amount
    print(f'Доля объявлений, опубликованных в выходные: {share:.2%}')

def m3_s5_05_03():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    df['first_day_exposition'] = pd.to_datetime(df['first_day_exposition'])
    df['last_date'] = df['first_day_exposition'] + pd.to_timedelta(df['days_exposition'], unit='d')
    df['last_week_day'] = df['last_date'].dt.day_name()
    result = df['last_week_day'].value_counts()
    print('Распределение объявлений по дням недели:')
    print(result)

def m3_s5_05_04():
    import pandas as pd
    df = pd.read_csv('real_estate_data_n_missing.csv')
    df['first_day_exposition'] = pd.to_datetime(df['first_day_exposition'])
    new_data = pd.DataFrame({'new_ts': {
        21742: 1509867600, 14226: 1546108070, 22399: 1598106500,
        22883: 1524814700, 20657: 1567715600, 559: 1501114000, 19955: 1493447600
    }})
    new_data['new_dt'] = pd.to_datetime(new_data['new_ts'], unit='s')
    df.loc[new_data.index, 'first_day_exposition'] = new_data['new_dt']
    print(df.loc[new_data.index, 'first_day_exposition'])
