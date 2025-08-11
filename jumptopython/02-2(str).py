"hello world"
'python is fun'

"""life is too short, you need python"""
'''life is too short, you need python'''

food = "python's favorite food is perl"
food_2 = 'python\'s favorite food is perl'
multiline = "Life is too short\nyou need python"
multiline_2 = '''life is too short 
you need python'''

print(food)
print(food_2)
print(multiline)
print(multiline_2)

head = "python"
tail = "is fun!\t"

print(head + tail)

head += tail

print(head)
print(head*2)
print("="*17)

#len
print(len(food))

#indexing & slicing
print(food[9], food[-2])

print(food[0]+food[2]+food[9], "\t", food[0:4], "\t", food[19:-1], "\t", food[:5], "\t", food[10:], "\t", food[:]) #food[0:4]0부터 4전까지(pyth)
print(food[:2]+'son'+food[6:]) #multiline[1] = 'u' 불가

#fomatting
print("i eat %d apples" %3)
print("i eat %s apples" %"five")
print(food[:9], "%s" %"favorite", food[17:])
print("i ate %s apples and %d perls" %(4, 6)) #%s에는 모든 타입 가능
print("i ate %d apples and %s perls" %(5, "six"))
print("error is %d%%" %98) # error is %d%는 에러남. %%두개

print("%10s" %"hi") #전체길이 10, hi 8,9에 위치
print("%-10sjane" %"hi")
print("%0.4f" %3.141592)

number = 10
day = "three"
print("i ate {0} apples. so i was sick for {1} days.".format(number, day))
print("i ate {numbers}".format(numbers = 5))

print("{0:<10}".format("hi")) #왼쪽 정렬
print("{0:>10}" .format("hi")) #오른쪽 정렬
print("{0:^10}" .format("hi")) #가운데 정렬
print("{0:s^10}" .format("hi")) #'s'로 공백 채우기

print(f"{day, number}")
print(f"hi", day, number)

#내장함수
food.count('p') # p 개수
print(food.find('o'), food.index('y')) #처음 존재하는 위치 찾기, 문자열 안에 없을 시, find는 -1반환, index는 에러
print('.'.join(food)) #food문자열 각 원소마다 . 삽입
print(food.upper()) #대문자 -> 소문자
print(food.split()) #문장별로 나누기
print(food.isalpha()) #문자열이 알파벳으로만 구성되있는지 확인
print(food.isdigit()) #문자열이 숫자로만 구성되어있는지 확인
















