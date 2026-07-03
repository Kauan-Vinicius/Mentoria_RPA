#Herança
class Pizza:
    def __init__(self):
        self.pedacos = 8
        self.formato = 'quadrada'
        self.ingredientes = []

class primeirametade(Pizza):
    ...

class segundametade(Pizza):
    def __init__(self, sabor_segunda=None, **kwargs):
        super().__init__(**kwargs)
        if sabor_segunda:
            self.ingredientes.append(sabor_segunda)
    
    def sabor_unico(self, sabor):
        self.ingredientes.append(sabor)
        
class meioameio(primeirametade, segundametade):
    def __init__(self, sabor_primeira=None, sabor_segunda=None):
        super().__init__(sabor_primeira=sabor_primeira, sabor_segunda=sabor_segunda)
        self.ingredientes.append('borda de catupiry')
        self.ingredientes.append('orégano')
    
class PizzaDoce(Pizza):
    def __init__(self, sabor=None, **kwargs):
        super().__init__(**kwargs)
        self.pedacos = 4
        self.formato = 'retangular'
        if sabor:
            self.ingredientes.append(sabor)
        self.ingredientes.append('chocolate')
        self.ingredientes.append('granulado')
        

pizza_meioameio = meioameio("Mussarela", "Calabresa")
print(f"pizza salgada tem {pizza_meioameio.pedacos} pedaços")
print(f"pizza salgada tem formato {pizza_meioameio.formato}")
print(f"pizza salgada tem ingredientes {pizza_meioameio.ingredientes}")

pizzadoce = PizzaDoce("Morango")
print(f"pizza doce tem {pizzadoce.pedacos} pedaços")
print(f"pizza doce tem formato {pizzadoce.formato}")
print(f"pizza doce tem ingredientes {pizzadoce.ingredientes}")
