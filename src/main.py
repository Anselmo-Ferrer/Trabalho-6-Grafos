import sys
from graph import Graph
from tree_isomorphism import TreeIsomorphism


def main():
    if len(sys.argv) != 3:
        print("Uso: python main.py arquivo1.txt arquivo2.txt")
        sys.exit(1)

    file1 = sys.argv[1]
    file2 = sys.argv[2]

    tree1 = Graph.from_file(file1)
    tree2 = Graph.from_file(file2)

    print("=" * 55)
    print("Arvore 1:")
    print(tree1)
    print()
    print("Arvore 2:")
    print(tree2)

    analysis1 = TreeIsomorphism(tree1)
    analysis2 = TreeIsomorphism(tree2)

    print()
    print("=" * 55)
    print("Validacao das entradas:")
    print(f"  [1] {analysis1.get_validation_message()}")
    print(f"  [2] {analysis2.get_validation_message()}")

    if not analysis1.is_tree():
        print()
        print("Comparacao interrompida: a primeira entrada nao e uma arvore valida.")
        sys.exit(1)

    if not analysis2.is_tree():
        print()
        print("Comparacao interrompida: a segunda entrada nao e uma arvore valida.")
        sys.exit(1)

    centers1 = analysis1.get_centers()
    centers2 = analysis2.get_centers()

    print()
    print("=" * 55)
    print("Centro(s):")
    print(f"  [1] {centers1}")
    print(f"  [2] {centers2}")

    code1 = analysis1.get_canonical_encoding()
    code2 = analysis2.get_canonical_encoding()

    print()
    print("=" * 55)
    print("Codificacao canonica:")
    print(f"  [1] {code1}")
    print(f"  [2] {code2}")

    print()
    print("=" * 55)
    if code1 == code2:
        print("Veredito: as arvores SAO ISOMORFAS.")
    else:
        print("Veredito: as arvores NAO SAO ISOMORFAS.")
    print("=" * 55)


if __name__ == "__main__":
    main()
