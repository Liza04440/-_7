year = int(input("Введите год: "))
cent = (abs(year) - 1) // 100 + 1
if cent == 1:
    c = 'I'
elif cent == 2:
    c = 'II'
elif cent == 3:
    c = 'III'
elif cent == 4:
    c = 'IV'
elif cent == 5:
    c = 'V'
elif cent == 6:
    c = 'VI'
elif cent == 7:
    c = 'VII'
elif cent == 8:
    c = 'VIII'
elif cent == 9:
    c = 'IX'
elif cent == 10:
    c = 'X'
elif cent == 11:
    c = 'XI'
elif cent == 12:
    c = 'XII'
elif cent == 13:
    c = 'XIII'
elif cent == 14:
    c = 'XIV'
elif cent == 15:
    c = 'XV'
elif cent == 16:
    c = 'XVI'
elif cent == 17:
    c = 'XVII'
elif cent == 18:
    c = 'XVIII'
elif cent == 19:
    c = 'XIX'
elif cent == 20:
    c = 'XX'
elif cent == 21:
    c = 'XXI'
elif cent == 22:
    c = 'XXII'
elif cent == 23:
    c = 'XXIII'
elif cent == 24:
    c = 'XXIV'
elif cent == 25:
    c = 'XXV'

if year < 0:
    print (abs(year), 'год до н.э.,', cent, 'век до н.э.')
elif year > 0:
    print(abs(year), "год н.э.,", cent, 'век н.э.')
    if (year % 4 == 0 and year % 100 != 0) or  (year % 400 == 0):
        print('Год является високосным')
elif year == 0:
    print('Нет нулевого года')

