list_1 = []
list_2 = [1,2,3,4]
list_3 = ['life', 'is', 'too', 'short']
list_4 = [0,1,2,['a','b','c']]
print(list_1, list_2, list_3)

#indexing
print(list_3[0], list_4[-1]) 
print(list_3[0]+list_3[3], list_2[1]+list_2[3])
print(list_4[3][1])
print(list_2+list_4)
print(list_2*3)
print(len(list_4[3]))

str(list_2) #list_2의 타입 정수->문자열

#수정, 삭제
list_2[2] = 9 #3을 9로 변경
print(list_2)
del list_1 #list_1자체를 삭제
del list_4[3][2] #list_4의 [3][2] 삭제
print(list_4)
del(list_2[:2]) #index 2 이전까지 삭제
print(list_2)

#내장함수
list_3.append('hi') #맨 뒤에 hi 이어붙이기 
print(list_3)
list_3.sort() #오름차순 
print(list_3)
list_4[3].insert(1,6) #list_4[3][1]에 6 삽입
print(list_4)
list_4[3].remove(6) #list_4[3]에서의 숫자 6 삭제(인덱스 위치 아님)
print(list_4)
list_3.pop(2) #3번째 요소 삭제
print(list_3)