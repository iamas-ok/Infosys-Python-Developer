import copy
org_list = [[4, 54, 7], [8, 45, 65]]
shallow_copy=  copy.copy(org_list)
shallow_copy[0][0]= 100
print(org_list)
print(shallow_copy)

listt= [[4, 58, 42],[78,45,4]]  
Deep_copy = copy.deepcopy(listt)
Deep_copy[0][0]= 200
print(listt)
print(Deep_copy)