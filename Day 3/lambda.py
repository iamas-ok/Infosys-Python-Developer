person  = [("Ashok", 14), ("Rahul", 45), ("Rinka",29)]
sortd_person = sorted(person, key= lambda person: person[1])
print("sorted by age : " , sortd_person)

adults = list(filter(lambda person: person[1]>=18,person))
print("Adults : ", adults)