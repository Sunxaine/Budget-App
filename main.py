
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
    total_spend = 0
    porcentage_spend = []
    spend_list = []

    for itens in categories:
        for amounts in itens.ledger:
            if amounts['amount'] < 0:
                val  = -amounts['amount']
                total_spend += val 
                spend_list.append(val)
    
    #calculando a porcentagem e arredondando para o multiplo de 10 mais baixo e transformando em int 
    for index, jndex in enumerate(spend_list):
        porcentage_not_rounded = ((spend_list[index] / total_spend) * 100)
        sobra_da_divisão       =  porcentage_not_rounded % 10
        porcentage_rounded     = porcentage_not_rounded - sobra_da_divisão
        porcentage_spend.append(int(porcentage_rounded))
        

    for index, jndex in enumerate(porcentage_spend):
        match jndex:
            case n if n> 10:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 20:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 30:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 40:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 50:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 60:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 70:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 80:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 90:
                print(porcentage_spend[index])
                print("o", end='')
                continue
            case n if n> 100:
                print(porcentage_spend[index])
                print("o", end='')
                continue

            case _:
                print("o")
                
    # print('Spend List:',spend_list)
    # print('Porcentage Spend:',porcentage_spend)
    # print('Total Spend:',total_spend)

def main():
    food = Category('Food')
    clothing = Category('Clothing')
    auto = Category('Auto')

    food.deposit(1000, 'initial deposit')
    clothing.deposit(500, 'initial deposit')
    auto.deposit(500)

    food.withdraw(60, 'groceries')
    clothing.withdraw(30, 'new t-shirt')
    auto.withdraw(100, 'fuel')

    l =[food, clothing, auto]

    create_spend_chart(l)

if __name__ == "__main__":
    main()
        

    
