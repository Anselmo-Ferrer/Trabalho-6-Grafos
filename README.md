# T6 - Identificacao de Isomorfismo em Arvores

**Disciplina:** Resolução de Problemas com Grafos  
**Orientador:** Prof. Me Ricardo Carubbi  
**Grupo:**
- Anselmo Teixeira — 2410414
- João Marcelo Jucá — 2410392
- Thigo Victor Ferreira — 2410413

---

## Vídeo explicativo

> Link: https://drive.google.com/drive/folders/1gUIdmGNeoxsyX7eDeCEMrDPL53doJ6ub?usp=sharing

---

## Descrição

Programa que lê duas árvores não direcionadas no formato **algs4** e determina se elas são **isomorfas** usando **codificação canônica**. A solução valida cada entrada, encontra o(s) centro(s) por remoção iterativa de folhas, codifica recursivamente cada subárvore com os filhos ordenados lexicograficamente e compara as representações finais — garantindo um resultado estruturalmente correto e independente da ordem de leitura das arestas.

---

## Estrutura

```text
projeto/
├── README.md
├── dados/
│   ├── invalid-ciclo3.txt
│   ├── iso-path4-a.txt
│   ├── iso-path4-b.txt
│   ├── nao-iso-estrela5.txt
│   ├── nao-iso-path5.txt
│   ├── unico-centro-a.txt
│   └── unico-centro-b.txt
└── src/
    ├── bag.py
    ├── graph.py
    ├── main.py
    └── tree_isomorphism.py
```

## Execucao

No diretorio `src`, execute:

```bash
python main.py ../dados/arquivo1.txt ../dados/arquivo2.txt
```

## Casos de teste

```bash
python main.py ../dados/iso-path4-a.txt ../dados/iso-path4-b.txt
python main.py ../dados/nao-iso-path5.txt ../dados/nao-iso-estrela5.txt
python main.py ../dados/unico-centro-a.txt ../dados/unico-centro-b.txt
python main.py ../dados/invalid-ciclo3.txt ../dados/iso-path4-a.txt
```
