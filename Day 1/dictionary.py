stock_prices = {'company': 'Infosys', 'domain':'I.T.', 'price': 190}

#Type of data
print(type(stock_prices))

print(stock_prices)

#To get a element value
print(stock_prices['price'])

#To update a element value
stock_prices['price']=195
print(stock_prices)

# Delete a element from dictionary
del stock_prices['price']
print(stock_prices)

#new element in dictionary
stock_prices['prices']=[190,195,210]

print(stock_prices)

#to check the length of the dictionary

print(len(stock_prices))


                        #Methods of dictionary

#to get all the values in tuple format
print(stock_prices.items())

#to get all the values from a dictionary
print(stock_prices.values())
print(*stock_prices.values())

#To get all the keys from a dictionary
print(stock_prices.keys())


print(list(stock_prices.values()))

#To clear the dictionary, it return blank dictionary
print(stock_prices.clear())

