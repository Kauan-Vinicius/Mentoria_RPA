# 1. Primeira Classe Pai
class Ave:
    def __init__(self):
        self.tem_penas = True
        self.bota_ovos = True
        self.cor = "Amarelo"

# 2. Segunda Classe Pai
class Pet:
    def __init__(self):
        self.precisa_de_carinho = True
        self.vive_em_casa = True
        self.cor = "Verde"
    
    def fazer_carinho(self):
        print("Fazendo carinho... A ave está feliz!")

# 3. A Classe Filha (Herança Múltipla)
class Agapornis(Ave, Pet):
    def __init__(self, nome_parceiro):
        print(f"Iniciando a criação do Agapórnis {nome_parceiro}...")

        super().__init__()
        
        self.nome_parceiro = nome_parceiro
        print(f"{self.nome_parceiro}, com a cor {self.cor}.")

agapornis1 = Agapornis("Louro José")
agapornis1.fazer_carinho()