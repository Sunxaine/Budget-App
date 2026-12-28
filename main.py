
class Category:
    def __init__(self, name):
        self.name   = name
        self.ledger = []   #list of transactions

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        negative_amount = -amount if amount > 0 else amount

        if not self.check_funds(amount):
            return   False
        
        self.ledger.append({'amount': negative_amount, 'description': description})
        return   True 

    def get_balance(self):
       return sum(amount['amount'] for amount in self.ledger)

    def check_funds(self, amount):
        return amount <= self.get_balance()
         
    def transfer(self,amount, destination):
        if not self.withdraw(amount, f'Transfer to {destination.name}'):
            return False
        destination.deposit(amount, f'Transfer from {self.name}')
        return True

    def __str__(self):
        title = f"{self.name:*^30}\n"
        formated_text = title

        for iten in self.ledger:
            formated_text += f'{iten['description']:<23.23}{iten['amount']:>7.2f}\n'

        saldo = self.get_balance()
        formated_text += f'Total: {saldo:.2f}\n'
        return formated_text

def create_spend_chart(categories):
    soma = 0
    for itens in categories:
        soma += itens.get_balance()
    print(f'{soma:.2f}')

    pass

def main():
    food = Category('Food')
    food.deposit(1000, 'initial deposit')
    food.deposit(1000, 'initial deposit')
    food.withdraw(10.15, 'groceries')
    food.withdraw(15.89, 'restaurant and more food for dessert')
    clothing = Category('Clothing')
    food.transfer(50, clothing)
    l = [food,clothing]
    create_spend_chart(l)

if __name__ == "__main__":
    main()

#para achar quantos x% de Y um valor representa:
# ex: quanto 23% representa de 2873:
# 23% de 256  -> (val) 256 × 23 (%) ÷ 100 ('por cento') = 58,88 (representa 23% de 256)

#para achar quanto X representa em porcentagem em relação a Y:
#divida a parte pelo total e multiplique por 100.
#ex: 45 representa quantos % de 180? -> (representa) 45 ÷ (val)180 × 100('por cento') = 25%
        

    
