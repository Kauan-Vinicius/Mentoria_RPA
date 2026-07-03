class Asa:
    def voar(self):
        print("voando")

class Ave:
    def __init__(self, cor):
        self.tem_penas = True
        self.bota_ovos = True
        self.cor = cor
    
    def voar(self):
        Asa().voar()

agapornis1 = Ave("Amarelo")
print(f"O agapornis1 é da cor {agapornis1.cor} e está ", end="")
agapornis1.voar()