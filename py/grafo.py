# padrão aedlib 2.6


from heap import MonteSocial
from ordenacao import OrdenadorSocial


class GrafoSocial:

    def __init__(self, capacidade_id=0):
        self.capacidade = capacidade_id
        self.seguindo = [[] for _ in range(capacidade_id + 1)]
        self.seguidores = [[] for _ in range(capacidade_id + 1)]
        self.ativos = [False for _ in range(capacidade_id + 1)]
        self.total_vertices = 0
        self.total_arestas = 0

    def social_garantir_capacidade(self, id_usuario):
        if id_usuario <= self.capacidade:
            return
        diferenca = id_usuario - self.capacidade
        for _ in range(diferenca):
            self.seguindo.append([])
            self.seguidores.append([])
            self.ativos.append(False)
        self.capacidade = id_usuario

    def social_adicionar_vertice(self, id_usuario):
        self.social_garantir_capacidade(id_usuario)
        if not self.ativos[id_usuario]:
            self.ativos[id_usuario] = True
            self.total_vertices += 1

    def social_adicionar_aresta(self, seguidor_id, seguido_id):
        self.social_adicionar_vertice(seguidor_id)
        self.social_adicionar_vertice(seguido_id)
        self.seguindo[seguidor_id].append(seguido_id)
        self.seguidores[seguido_id].append(seguidor_id)
        self.total_arestas += 1

    def social_contar_seguindo(self, id_usuario):
        if id_usuario < 0 or id_usuario > self.capacidade:
            return 0
        return len(self.seguindo[id_usuario])

    def social_contar_seguidores(self, id_usuario):
        if id_usuario < 0 or id_usuario > self.capacidade:
            return 0
        return len(self.seguidores[id_usuario])

    def social_sugerir_conexoes(self, id_usuario, k, usuarios_por_id):
        if id_usuario < 0 or id_usuario > self.capacidade or not self.ativos[id_usuario] or k <= 0:
            return []

        ja_segue = [False for _ in range(self.capacidade + 1)]
        ja_segue[id_usuario] = True
        for seguido_id in self.seguindo[id_usuario]:
            ja_segue[seguido_id] = True

        comuns = [0 for _ in range(self.capacidade + 1)]
        candidatos_ids = []

        for intermediario_id in self.seguindo[id_usuario]:
            for candidato_id in self.seguindo[intermediario_id]:
                if not ja_segue[candidato_id] and self.ativos[candidato_id]:
                    if comuns[candidato_id] == 0:
                        candidatos_ids.append(candidato_id)
                    comuns[candidato_id] += 1

        itens = []
        for cid in candidatos_ids:
            itens.append([comuns[cid], usuarios_por_id[cid]])

        def social_eh_melhor_sugestao(a, b):
            if a[0] != b[0]:
                return a[0] > b[0]
            return a[1].usuario < b[1].usuario

        return MonteSocial.social_selecionar_top_k(itens, k, social_eh_melhor_sugestao)

    def social_encontrar_comunidades(self):
        visitado = [False for _ in range(self.capacidade + 1)]
        tamanhos = []
        isolados = 0

        for id_inicial in range(self.capacidade + 1):
            if not self.ativos[id_inicial] or visitado[id_inicial]:
                continue

            fila = [id_inicial]
            inicio = 0
            visitado[id_inicial] = True
            tamanho_comunidade = 0

            while inicio < len(fila):
                atual = fila[inicio]
                inicio += 1
                tamanho_comunidade += 1

                for viz in self.seguindo[atual]:
                    if self.ativos[viz] and not visitado[viz]:
                        visitado[viz] = True
                        fila.append(viz)

                for viz in self.seguidores[atual]:
                    if self.ativos[viz] and not visitado[viz]:
                        visitado[viz] = True
                        fila.append(viz)

            tamanhos.append(tamanho_comunidade)
            if tamanho_comunidade == 1:
                isolados += 1

        ordenador = OrdenadorSocial()

        def social_maior_primeiro(a, b):
            return a > b

        tamanhos_ordenados = ordenador.social_merge_sort(tamanhos, social_maior_primeiro)
        return [tamanhos_ordenados, isolados]
