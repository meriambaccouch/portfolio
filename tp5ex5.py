temperatures=[12,33,42,18,26]
print(temperatures)
fahrenheit=map(lambda c:c*9/5+32,temperatures)
print(list(fahrenheit))
temp_sup=filter(lambda c:c>20,temperatures)
print(list(temp_sup))
listes=[("meriam",18),("ali",50),("youssef",15),("najiba",42)]
print(sorted(listes,key=lambda age:age[1]))


