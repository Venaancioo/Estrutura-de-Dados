class Nodo:
    def __init__(self, numero, cor):
        self.numero = numero
        self.cor = cor
        self.proximo = None  # Ponteiro para o próximo nodo


class ListaEncadeada:
    def __init__(self):
        self.head = None  # Cabeça da lista (início da fila)
        self.proximo_numero_V = 1    # Cartões VERDES começam em 1
        self.proximo_numero_A = 201  # Cartões AMARELOS começam em 201

    def inserirSemPrioridade(self, nodo):
        # Insere no final da lista (para pacientes verdes)
        if self.head is None:
            self.head = nodo
        else:
            atual = self.head
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = nodo

    def inserirComPrioridade(self, nodo):
        # Insere após todos os 'A', antes dos 'V'
        if self.head is None:
            self.head = nodo
        elif self.head.cor == 'V':  # Se o primeiro é V, A entra no início
            nodo.proximo = self.head
            self.head = nodo
        else:
            atual = self.head
            # Avança enquanto o próximo também for A
            while atual.proximo is not None and atual.proximo.cor == 'A':
                atual = atual.proximo
            nodo.proximo = atual.proximo
            atual.proximo = nodo

    # Método para garantir que o usuário digite apenas A ou V
    def _obter_entrada_string(self, mensagem):
        while True:
            entrada = input(mensagem).upper().strip()
            if entrada in ['A', 'V']:
                return entrada
            else:
                print("Entrada inválida. Por favor, digite 'A' ou 'V'.")

    def inserir(self):
        # Solicita a cor e atribui o número automaticamente
        cor = self._obter_entrada_string("Digite a cor do cartão (A/V): ")

        if cor == 'A':
            numero = self.proximo_numero_A
            self.proximo_numero_A += 1
        else:
            numero = self.proximo_numero_V
            self.proximo_numero_V += 1

        nodo = Nodo(numero, cor)

        if self.head is None:
            self.head = nodo
        elif cor == 'V':
            self.inserirSemPrioridade(nodo)
        else:
            self.inserirComPrioridade(nodo)

    def imprimirListaEspera(self):
        # Exibe todos os pacientes na fila
        print("\n-*-*- Fila de Espera -*-*-")
        if self.head is None:
            print("Nenhum paciente na fila.")
            return

        atual = self.head
        while atual is not None:
            print(f"Cartão -> [{atual.cor}, {atual.numero}]")
            atual = atual.proximo
        print("-*-*-*-*-*-*-*-*-*-*-*-*-*")

    def atenderPaciente(self):
        # Remove e chama o primeiro paciente da fila
        if self.head is None:
            print("Nenhum paciente na fila para atender.")
        else:
            print(f"\nAtendendo paciente:\nCartão cor {self.head.cor} e número {self.head.numero}\n")
            self.head = self.head.proximo


def listaMenu():
        # Menu principal do sistema
        lista = ListaEncadeada()
        while True:
            print("\nMenu:")
            print("1 - Adicionar paciente à fila")
            print("2 - Mostrar pacientes na fila")
            print("3 - Chamar próximo paciente")
            print("4 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == '1':
                lista.inserir()
            elif opcao == '2':
                lista.imprimirListaEspera()
            elif opcao == '3':
                lista.atenderPaciente()
            elif opcao == '4':
                print("Encerrando o programa.")
                break
            else:
                print("Opção inválida. Escolha novamente.")


if __name__ == "__main__":
    listaMenu()