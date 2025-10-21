# Classe Nodo representa cada estado
class Nodo:
    def __init__(self, sigla, nomeEstado):
        self.sigla = sigla
        self.nomeEstado = nomeEstado
        self.proximo = None  # Ponteiro para o próximo nodo


# Classe TabelaHash com 10 posições (0 a 9)
class TabelaHash:
    def __init__(self):
        self.tabela = [None] * 10  # Inicia as 10 posições com None

    # Função hash que calcula a posição
    def funcao_hash(self, sigla):
        sigla = sigla.upper().strip()

        if sigla == "DF":  # Distrito Federal sempre vai para posição 7
            return 7
        else:
            return (ord(sigla[0]) + ord(sigla[1])) % 10

    # Insere um estado na tabela hash (sempre no início da lista)
    def inserir(self, sigla, nomeEstado):
        posicao = self.funcao_hash(sigla)
        novo = Nodo(sigla, nomeEstado)

        # Inserção no início (endereçamento em cadeia)
        novo.proximo = self.tabela[posicao]
        self.tabela[posicao] = novo

    # Imprime toda a tabela hash
    def imprimir(self):
        print("\n--- Tabela Hash ---")
        for i in range(10):
            print(f"Posição {i}:", end=" ")

            if self.tabela[i] is None:
                print("None")
            else:
                atual = self.tabela[i]
                while atual is not None:
                    print(f"[{atual.sigla}]", end=" -> ")
                    atual = atual.proximo
                print("None")
        print("--------------------")


# Função principal para testar o programa
def main():
    tabela = TabelaHash()

    # Mostra tabela vazia
    print("Tabela Hash antes de inserir qualquer estado:")
    tabela.imprimir()

    # Lista com todos os 26 estados + DF
    estados = [
        ("AC", "Acre"), ("AL", "Alagoas"), ("AP", "Amapá"), ("AM", "Amazonas"),
        ("BA", "Bahia"), ("CE", "Ceará"), ("ES", "Espírito Santo"), ("GO", "Goiás"),
        ("MA", "Maranhão"), ("MT", "Mato Grosso"), ("MS", "Mato Grosso do Sul"),
        ("MG", "Minas Gerais"), ("PA", "Pará"), ("PB", "Paraíba"), ("PR", "Paraná"),
        ("PE", "Pernambuco"), ("PI", "Piauí"), ("RJ", "Rio de Janeiro"),
        ("RN", "Rio Grande do Norte"), ("RS", "Rio Grande do Sul"),
        ("RO", "Rondônia"), ("RR", "Roraima"), ("SC", "Santa Catarina"),
        ("SP", "São Paulo"), ("SE", "Sergipe"), ("TO", "Tocantins"),
        ("DF", "Distrito Federal")
    ]

    # Inserindo os 27 estados
    for sigla, nome in estados:
        tabela.inserir(sigla, nome)

    print("\nTabela Hash após inserir os 26 estados + DF:")
    tabela.imprimir()

    # Estado fictício (usando suas iniciais, por exemplo "Matheus Dias" → "MD")
    tabela.inserir("MD", "Matheus Dias")

    print("\nTabela Hash após inserir o estado fictício:")
    tabela.imprimir()


if __name__ == "__main__":
    main()