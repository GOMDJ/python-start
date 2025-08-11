#튜플은 값 변경 불가 const
tuple_1 = (1, ) #요소 1개면 뒤에 , 붙임
tuple_2 = (1, 2, 4, 8, 16)
tuple_3 = ('a', 'b', 'c', 'd')
tuple_4 = (2, 4, 'a', 'b')

#indexing
print(tuple_4[2])

#계산
tuple_5 = tuple_2+tuple_4
print(tuple_5)

print(len(tuple_5))
