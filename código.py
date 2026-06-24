class Node:
    def __init__(self, content):
        self.left = None
        self.right = None
        self.content = content


class Tree:
    def __init__(self):
        self.root = None

    def add(self, content, root=None):
        if self.root is None:
            self.root = Node(content)
            return

        if root is None:
            root = self.root

        if content > root.content:
            if root.right is None:
                root.right = Node(content)
            else:
                self.add(content, root.right)
        else:
            if root.left is None:
                root.left = Node(content)
            else:
                self.add(content, root.left)

    def search(self, content, root=None):
        if root is None:
            root = self.root

        if root is None:
            return False

        if root.content == content:
            return True

        if content < root.content:
            if root.left:
                return self.search(content, root.left)
            return False
        else:
            if root.right:
                return self.search(content, root.right)
            return False

    def remove(self, content):
        self.root = self._remove(self.root, content)

    def _remove(self, root, content):
        if root is None:
            return root

        if content < root.content:
            root.left = self._remove(root.left, content)

        elif content > root.content:
            root.right = self._remove(root.right, content)

        else:
            # Nó sem filhos
            if root.left is None and root.right is None:
                return None

            # Nó com apenas um filho
            if root.left is None:
                return root.right

            if root.right is None:
                return root.left

            # Nó com dois filhos
            menor = self._minValue(root.right)
            root.content = menor.content
            root.right = self._remove(root.right, menor.content)

        return root

    def _minValue(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current

    def printTreeInOrd(self, root=None):
        if root is None:
            root = self.root

        if root:
            if root.left:
                self.printTreeInOrd(root.left)

            print(root.content)

            if root.right:
                self.printTreeInOrd(root.right)


# Programa Interativo
tree = Tree()

while True:
    print("\n===== ÁRVORE BINÁRIA DE BUSCA =====")
    print("1 - Inserir")
    print("2 - Buscar")
    print("3 - Remover")
    print("4 - Exibir em Ordem")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome: ")
        tree.add(nome)

    elif opcao == "2":
        nome = input("Digite o nome para buscar: ")

        if tree.search(nome):
            print("Elemento encontrado!")
        else:
            print("Elemento não encontrado!")

    elif opcao == "3":
        nome = input("Digite o nome para remover: ")
        tree.remove(nome)
        print("Elemento removido!")

    elif opcao == "4":
        print("\nElementos da árvore:")
        tree.printTreeInOrd()

    elif opcao == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!")