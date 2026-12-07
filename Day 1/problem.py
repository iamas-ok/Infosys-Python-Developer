# consider a string : 'A futures contract is a derivative but the futures exchange doesn't call them
#  derivatives they call them futures'


line = "A futures contract is a derivative but the futures exchange doesn't call them derivatives they call them futures"

s = line.split()
print(s)
freq = {}
for i in s:
    if i in freq:
        freq[i]+= 1
    else :
       freq[i] =1

print(freq)       