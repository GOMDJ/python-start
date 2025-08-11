dic_1 = {'name' : 'hyun', 'phone' : '010-1111-1111', 'birth' : '1557'}
a = {1 : 'hi'}
a2 = {'a' : {1,2,3}}
print(dic_1, "\n", a, "\n", a2)
print(dic_1['name'])

#딕셔너리 쌍 추가, 삭제
a2[2] = 'b' #'2'가 3번째 인덱스를 나타내는 것이 아님. key값 2를 나타냄. value = 'b'
a2[5] = 'c'
a2[3] = 'd'
a2['name'] = 'c'
print(a2)

del a2[2], a2['name'] #key 2 , name 삭제 당연히 value도 삭제
print(a2)

#주의사항
same_key = {'name' : 'ham', 'name' : 'zzi', 'name' : 'lil'}
print(same_key) #키 중복 시 마지막 것만 출력

#key_is_list = {[1,3] : 'avv'}
# print(key_is_list)            #key는 list 사용 불가

#내장 함수
print(dic_1.keys()) #key 리스트 출력

print(dic_1.values()) #value 리스트 출력

print(dic_1.items()) #key, value 쌍 출력

print(a2.clear()) #딕셔너리 안의 모든 요소 삭제

print(dic_1.get('phone'), dic_1.get('asf')) #key로 value 얻기, key가 없을 시 none

print('name' in dic_1, 'dfa' in dic_1) #해당 키가 존재하면 true, 존재하지 않으면 false반환






 