# Busca A* (A-Estrela) - Problema do Mapa da Roménia (Russell & Norvig)

Este repositório contém uma implementação didática em Python do algoritmo de **Busca A* (A-Star)**, utilizando o cenário clássico de navegação do mapa da Roménia. O exemplo, as distâncias reais das estradas e as heurísticas foram extraídos do livro oficial *Inteligência Artificial: Uma Abordagem Moderna* de Stuart Russell e Peter Norvig.

## 📌 Contexto do Problema

Diferente da Busca Gulosa (que apenas olha para a frente), a Busca A* avalia os nós combinando o custo real já gasto para alcançar o nó ($g(n)$) com a estimativa heurística até ao objetivo ($h(n)$):

$$f(n) = g(n) + h(n)$$

Como a nossa função heurística $h(n)$ é a **distância em linha reta**, ela é **admissível** (nunca superestima o custo real) e **consistente**, o que garante que a busca A* encontre o **caminho ótimo** (mais curto).

---

## 1. O que é a Busca A*?

A **Busca A* (A-Star / Busca Estrela)** é um dos algoritmos de busca informada mais populares e eficientes da Inteligência Artificial. Ao contrário da Busca Gulosa (que apenas olha para a frente) e da Busca Cega (que não usa pistas), o $A^*$ combina o **passado** e o **futuro** para tomar a decisão perfeita.

### Como funciona a tomada de decisão?
O $A^*$ avalia os nós da árvore/grafo utilizando uma **função de avaliação global $f(n)$**:

$$f(n) = g(n) + h(n)$$

Onde:
* **$g(n)$**: É o custo real do caminho já percorrido desde a cidade de origem até ao nó atual $n$ (quilómetros reais acumulados nas estradas).
* **$h(n)$**: É o custo estimado (heurística) do nó atual $n$ até ao objetivo final (**Bucareste**), representado pela distância em linha reta.

Ao somar $g(n)$ e $h(n)$, a função $f(n)$ devolve o *custo total estimado do caminho mais barato que passa pelo nó $n$*.

[Image of A* search tree expansion]

### Por que razão o A* é Ótimo e Completo?
Para garantir que o $A^*$ encontre sempre o caminho mais curto (otimalidade), a função heurística $h(n)$ deve ser **admissível** e **consistente**:
1. **Admissível:** Nunca pode superestimar o custo real até ao objetivo. Como a linha reta é geometricamente a menor distância possível entre dois pontos, a heurística do livro nunca assume um valor maior do que a estrada real.
2. **Consistente (ou Monotónica):** Para cada nó $n$ e cada sucessor $n'$ gerado por uma ação $a$, o custo estimado de alcançar o objetivo a partir de $n$ não é maior do que o custo real de ir de $n$ a $n'$ somado ao custo estimado a partir de $n'$.

---

## 2. Análise Detalhada do Código Python

Vamos analisar as diferentes secções do script `busca_asterisco.py` para compreender como a matemática do algoritmo se traduz em lógica de programação:

### A. Estrutura do Grafo com Pesos Reais $g(n)$
```python
grafo = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    ...
}
