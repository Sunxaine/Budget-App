
class Category:
    def __init__(self, name):
        self.name   = name
        self.ledger = []   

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
            formated_text += f'{iten["description"]:<23.23}{iten["amount"]:>7.2f}\n'

        saldo = self.get_balance()
        formated_text += f'Total: {saldo:.2f}'
        return formated_text

def create_spend_chart(categories):
    spend_list = []
    total_spend = 0

    for itens in categories:
        gasto = 0
        for amounts in itens.ledger:
            if amounts['amount'] < 0:
                gasto = gasto - amounts['amount']
        spend_list.append(gasto)
        total_spend += gasto
    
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
        
        texto_formatado = texto_formatado + ' \n'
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

# Exemplos de entrada para testes.
# def main():
#     dados = [
#         ('Food',      1000, [(150, 'groceries'), (80, 'restaurant')]),
#         ('Clothing',   500, [(90, 'jeans'), (40, 't-shirt')]),
#         ('Auto',       800, [(200, 'fuel'), (120, 'repair')]),
#         ('Health',     600, [(75, 'pharmacy'), (110, 'doctor')]),
#         ('Home',      2000, [(700, 'rent'), (130, 'electricity')]),
#         ('Education',  900, [(250, 'course'), (60, 'books')]),
#         ('Leisure',    400, [(50, 'cinema'), (85, 'concert')]),
#         ('Travel',    1500, [(450, 'flight'), (300, 'hotel')]),
#         ('Pets',       300, [(70, 'pet food'), (45, 'vet')]),
#         ('Gifts',      200, [(35, 'birthday'), (500, 'jewelry')]),
#     ]

#     categorias = []
#     for nome, deposito, saques in dados:
#         categoria = Category(nome)
#         categoria.deposit(deposito, 'initial deposit')
#         for valor, descricao in saques:
#             if not categoria.withdraw(valor, descricao):
#                 print(f'{nome}: saldo insuficiente para {descricao} ({valor})')
#         categorias.append(categoria)

#     categorias[0].transfer(100, categorias[1])

#     for categoria in categorias:
#         print(categoria)
#         print()

#     print(create_spend_chart(categorias))


# if __name__ == "__main__":
#     main()
    
