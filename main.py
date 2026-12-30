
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
    spend_list = []
    total_spend = 0

    for itens in categories:
        for amounts in itens.ledger:
            if amounts['amount'] < 0:
                val  = -amounts['amount']
                total_spend += val 
                spend_list.append(val)
    
    #calculando a porcentagem e arredondando para o multiplo de 10 mais baixo e transformando em int 
    percentage_spend = []
    for index, jndex in enumerate(spend_list):
        percentage_not_rounded = ((spend_list[index] / total_spend) * 100)
        sobra_da_divisão       =  percentage_not_rounded % 10
        percentage_rounded     = percentage_not_rounded - sobra_da_divisão
        percentage_spend.append(int(percentage_rounded))

    level = 100
    texto_formatado = f"Percentage spent by category\n"
    while level >=0:
        texto_formatado = texto_formatado + f"{level:>3}|"
        
        for porcentagem in percentage_spend:
            if porcentagem >= level:
                texto_formatado = texto_formatado + ' o '
            else:
                texto_formatado = texto_formatado + '   '
        
        texto_formatado = texto_formatado + '\n'
        level = level - 10
    texto_formatado = texto_formatado + '    -' + '---' * len(percentage_spend)+ '\n'

    longest = 0
    for iten in categories:
        if len(iten.name)> longest:
            longest = len(iten.name)

    for i in range(longest):
        texto_formatado = texto_formatado + '     '
        for iten in categories:
            if i < len(iten.name):
                texto_formatado = texto_formatado + iten.name[i] + '  '
            else: 
                texto_formatado = texto_formatado + '   '
        if i < longest - 1:
            texto_formatado = texto_formatado + '\n'
    return texto_formatado

    # print('Spend List:',spend_list)
    # print('Porcentage Spend:',percentage_spend)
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

    print(create_spend_chart(l))

if __name__ == "__main__":
    main()
        

    
