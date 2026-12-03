text1 = "кот собака попугай хомяк"
text2 = "собака кошка кот рыбка"
t1 = text1.lower().split()
t2 = text2.lower().split()
v1 = set(t1)
v2 = set(t2)
result = v1 & v2
print(result)
