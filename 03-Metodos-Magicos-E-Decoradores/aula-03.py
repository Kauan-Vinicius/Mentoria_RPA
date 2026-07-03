class Pizza:
    def __init__(self, sabor: str, ingredientes: list = []):
        self.sabor = sabor
        self.qtde_fatias = 8
        self.ingredientes = ingredientes #ingredientes é uma lista vazia

# 1. DUNDER DE REPRESENTAÇÃO (__str__)
# Ensina o que mostrar quando usamos print(pizza)
    def __str__(self):
        return f"A pizza de sabor {self.sabor} tem {self.qtde_fatias} fatias e ingredientes: {self.ingredientes}"

# 2. DUNDER DE TAMANHO (__len__)
# Ensina o Python o que responder se usarmos a função len(pizza)
    def __len__(self):
        return self.qtde_fatias

# 3. DUNDERS DE COMPARAÇÃO (__eq__ e __gt__)
# __eq__ (Equal): Ensina o que fazer quando usamos "=="
    def __eq__(self, other):
        sao_iguais = self.sabor == other.sabor and self.ingredientes == other.ingredientes
        return self.sabor == other.sabor and self.ingredientes == other.ingredientes

# __gt__ (Greater Than): Ensina o que fazer quando usamos ">"
    def __gt__(self, other):
        if self.qtde_fatias > other.qtde_fatias:
            return f"A pizza de sabor {self.sabor} tem mais fatias que a pizza de sabor {other.sabor}"
        else:
            return False

    def __lt__(self, other):
        if self.qtde_fatias < other.qtde_fatias:
            return f"A pizza de sabor {self.sabor} tem menos fatias que a pizza de sabor {other.sabor}"
        else:
            return False

# 4. DUNDER DE ACESSO (__getitem__)
# Ensina a pizza a se comportar como uma lista usando colchetes: pizza
    def __getitem__(self, index):
        return self.ingredientes[index]

# 5. DUNDER DE CHAMADA (__call__)
# Permite que você "chame" o objeto como se ele fosse uma função: pizza()
    def __call__(self):
        if self.qtde_fatias <= 0:
            return "Não há mais fatias de pizza!"

        self.qtde_fatias -= 1

        if self.qtde_fatias == 0:
            return "Você comeu a última fatia de pizza!"
        if self.qtde_fatias == 1:
            return "Você comeu uma fatia de pizza! Agora só resta 1 fatia."
        return f"Você comeu uma fatia de pizza! Agora só restam {self.qtde_fatias} fatias."

pizza_calabresa = Pizza("Calabresa", ["queijo", "tomate"])
pizza_mussarela = Pizza("Mussarela", ["queijo", "tomate", "orégano"])
pizza_brotinho = Pizza("Frango", ["queijo", "tomate", "orégano", "azeitona"])

pizza_calabresa.qtde_fatias = 3
print(pizza_calabresa)
print(f"{len(pizza_calabresa)} fatias")
print(pizza_calabresa())
print(pizza_calabresa())
print(pizza_calabresa())
print(pizza_calabresa())
