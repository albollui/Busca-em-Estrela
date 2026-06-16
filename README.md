# Busca A* (A-Estrela) - Problema do Mapa da Roménia (Russell & Norvig)

Este repositório contém uma implementação didática em Python do algoritmo de **Busca A* (A-Star)**, utilizando o cenário clássico de navegação do mapa da Roménia. O exemplo, as distâncias reais das estradas e as heurísticas foram extraídos do livro oficial *Inteligência Artificial: Uma Abordagem Moderna* de Stuart Russell e Peter Norvig.

## 📌 Contexto do Problema

Diferente da Busca Gulosa (que apenas olha para a frente), a Busca A* avalia os nós combinando o custo real já gasto para alcançar o nó ($g(n)$) com a estimativa heurística até ao objetivo ($h(n)$):

$$f(n) = g(n) + h(n)$$

Como a nossa função heurística $h(n)$ é a **distância em linha reta**, ela é **admissível** (nunca superestima o custo real) e **consistente**, o que garante que a busca A* encontre o **caminho ótimo** (mais curto).

### Componentes de Custo:
* $g(n)$: Quilómetros reais acumulados nas estradas entre as cidades.
* $h(n)$: Distância em linha reta de cada cidade até **Bucareste**.
