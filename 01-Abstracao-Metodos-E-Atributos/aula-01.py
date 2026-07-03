# 1 - Em Python, qual é a finalidade primordial do método especial `__init__` em uma classe?
"""
A. Inicializar o estado de um objeto quando ele é criado. X
B. Remover o objeto da memória quando ele não for mais referenciado.
C. Garantir que a classe possa ser herdado por outras estruturas.
D. Alocar fisicamente o espaço de memória para a nova instância.
"""

# 2 - Ao definir um método de instância, qual é a função fundamental do parâmetro `self`?
""" 
A. Proteger o método contra chamadas externas à hierarquia de classes.
B. Representar a instância atual da classe, permitindo acesso aos seus atributos e outros métodos. X
C. Definir que o método é estático e não depende de dados do objeto.
D. Acessar a própria classe para modificar atributos estáticos.
"""

# 3 - Qual afirmação descreve corretamente o comportamento de um atributo de classe?
"""
A. Cada instância criada recebe uma cópia privada e independente deste atributo.
B. Eles são destruídos automaticamente assim que o primeiro objeto da classe é deletado.
C. Ele é uma variável declarada diretamente dentro do corpo da classe e compartilhada por todas as instâncias. X
D. Eles só podem ser acessados por métodos estáticos e não por métodos de instância.
"""

# 4 - Desafio Prático: Escrevendo o Código
# Sua tarefa é escrever o código em Python para duas classes diferentes e, em seguida, instanciar (criar) os objetos.
"""
    4.1. Crie a classe ContaBancaria (Com atributos)
        Atributos: Ao criar o objeto, a classe deve receber e guardar o titular (nome da pessoa) e o saldo (valor em dinheiro).
        Métodos:
            depositar(valor): Deve somar o valor ao saldo atual.
            sacar(valor): Deve subtrair o valor do saldo atual.
        Ação exigida: Escreva o código instanciando dois objetos diferentes dessa classe (por exemplo, uma conta para você e outra para outra pessoa) e execute alguns depósitos e saques para testar os métodos.
"""
class ContaBancaria:
    def __init__ (self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
    
    def sacar (self, valor):
        self.saldo -= valor

conta_joao = ContaBancaria("João", 2000)
conta_vitor = ContaBancaria("Vitor", 600)

conta_joao.depositar(500)
conta_joao.sacar(200)

conta_vitor.depositar(300)
conta_vitor.sacar(100)

print(conta_joao.titular, conta_joao.saldo)
print(f"{conta_joao.titular} tem R${conta_joao.saldo} na conta.")
print(conta_vitor.titular, conta_vitor.saldo)
print(f"{conta_vitor.titular} tem R${conta_vitor.saldo} na conta.")

"""
    4.2. Crie a classe Interruptor (Sem receber atributos na criação)
        Atributos: O método de inicialização (__init__) não deve pedir nenhum atributo ao usuário. Internamente, a classe deve ter apenas um estado chamado estado_ligado, que deve começar obrigatoriamente como False (desligado).
        Métodos:
            apertar(): Este método deve inverter o estado. Se o interruptor estiver False (desligado), vira True (ligado), e vice-versa.
        Ação exigida: Escreva o código instanciando um objeto dessa classe e chame o método apertar() duas ou três vezes.
"""
class Interruptor:
    def __init__(self):
        self.estado_ligado = False

    def apertar(self):
        if self.estado_ligado == False:
            self.estado_ligado = True
        else:
            self.estado_ligado = False


interruptor = Interruptor()

print(interruptor.estado_ligado)

interruptor.apertar()
print(interruptor.estado_ligado)

interruptor.apertar()
print(interruptor.estado_ligado)

interruptor.apertar()
print(interruptor.estado_ligado)