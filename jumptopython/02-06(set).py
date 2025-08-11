#문자열, 리스트 넣기 가능, set은 순서와 중복이 없다. 그러므로 인덱싱을 하려면 리스트나 튜플로 변환해야함
set_1 = set([3,2,1])
set_2 = set("hello") 
print(set_1, set_2)

list_1 = list(set_1) #set -> list
tuple_2 = tuple(set_2) #set -> tuple
print(list_1[1], tuple_2[3])

#교집합, 합집합, 차집합 구하기
s1 = set([1,2,3,4,5,6,7,8,9])
s2 = set([5,6,7,8,9,10,11,12.13])

print(s1 & s2, s1.intersection(s2)) #교집합
print(s1 | s2, s1.union(s2)) #합집합
print(s1 - s2, s2 - s1, s1.difference(s2), s2.difference(s1)) #차집합

#내장함수
s3 = set([1,3,5,7,9,11,13,15,17])
s4 = set([1,2,3,5,7,9,11,13,17])

s3.add(4) #s3집합에 숫자 4 추가, 하나만
print(s3)

s3.update([6,8]) #여러개 추가
#s3.update(10,12) list형식 지켜야됨
print(s3)

s3.remove(4) #삭제
print(s3)
#s3.remove([6,8]) 안됨. 하나씩 지워야함







