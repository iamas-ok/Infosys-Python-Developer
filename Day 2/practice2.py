class car():
    def __init__(self, Model, Brand, Fule_Type, Price):
        self.Model = Model
        self.Brand = Brand
        self.Fule_Type = Fule_Type
        self.Price = Price

    def dispaly_info(self):
        print("Brand : ", self.Brand)
        print("Model : ", self.Model )
        print("Fule Type : " , self.Fule_Type)
        print("Price : ", self.Price )
        print("Price After 10% Discount : " , self.Price - self.Price*(10/100))
    
c1 = car("Roadstar","Tesla", "Electric", 20000000 )
c1.dispaly_info()