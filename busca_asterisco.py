import heapq

# =============================================================================
# DATASET: Mapa da Roménia (Baseado no livro de Russell & Norvig)
# =============================================================================

# 1. Definição do Grafo com pesos g(n): Distância real por estrada entre cidades adjacentes
grafo = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99), ('Rimnicu Vilcea', 80)],
    'Fagaras': [('Sibiu', 99), ('Bucareste', 211)],
    'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Craiova': [('Drobeta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
    'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
    'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucareste', 101)],
    'Bucareste': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)]
}

# 2. Valores da Heurística h(n): Distância em linha reta até Bucareste
heuristica = {
    'Arad': 366, 'Bucareste': 0, 'Craiova': 160, 'Drobeta': 242, 
    'Eforie': 161, 'Fagaras': 176, 'Giurgiu': 77, 'Hirsova': 151, 
    'Iasi': 226, 'Lugoj': 244, 'Mehadia': 241, 'Neamt': 234, 
    'Oradea': 380, 'Pitesti': 100, 'Rimnicu Vilcea': 193, 
    'Sibiu': 253, 'Timisoara': 329, 'Urziceni': 80, 'Vaslui': 199, 
    'Zerind': 374
}

# =============================================================================
# ALGORITMO: Busca A* (A-Estrela)
# =============================================================================

def busca_a_estrela(origem, destino):
    """
    Executa a busca A* a partir de uma cidade de origem até ao destino.
    A prioridade na borda é definida por f(n) = g(n) + h(n).
    """
    # Fila de prioridade (borda): (f_total, g_acumulado, cidade_atual, caminho_percorrido)
    borda = []
    f_inicial = 0 + heuristica[origem]
    heapq.heappush(borda, (f_inicial, 0, origem, [origem]))
    
    # Dicionário para guardar o menor custo g encontrado para cada cidade
    custos_g = {origem: 0}
    
    print(f"Iniciando busca A* de '{origem}' para '{destino}':\n")
    
    while borda:
        # Extrai o nó com o MENOR valor de f(n)
        f_atual, g_atual, cidade_atual, caminho = heapq.heappop(borda)
        
        print(f" -> Expandindo: {cidade_atual} | g = {g_atual}, h = {heuristica[cidade_atual]} | f = {f_atual}")
        
        # Teste de objetivo (Feito ao expandir o nó)
        if cidade_atual == destino:
            print("\n[Sucesso] Objetivo alcançado com o caminho ótimo!")
            return caminho, g_atual
            
        # Percorrer os vizinhos do nó atual
        for vizinho, custo_aresta in grafo.get(cidade_atual, []):
            novo_g = g_atual + custo_aresta
            
            # Se encontramos um caminho mais curto para o vizinho (ou se ele nunca foi visitado)
            if vizinho not in custos_g or novo_g < custos_g[vizinho]:
                custos_g[vizinho] = novo_g
                f_vizinho = novo_g + heuristica[vizinho]
                heapq.heappush(borda, (f_vizinho, novo_g, vizinho, caminho + [vizinho]))
                    
    print("\n[Falha] Não foi possível encontrar um caminho.")
    return None, float('inf')

if __name__ == "__main__":
    # Execução do cenário clássico do livro: de Arad a Bucareste
    caminho_solucao, custo_total = busca_a_estrela('Arad', 'Bucareste')
    
    if caminho_solucao:
        print("\nResultado do Caminho Ótimo Escolhido pelo A*:")
        print(" -> ".join(caminho_solucao))
        print(f"Custo total do percurso (g): {custo_total} km")
