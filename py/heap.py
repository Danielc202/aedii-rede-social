# padrão aedlib 2.6



def social_comparar_padrao(a, b):
    return a < b


class MonteSocial:
    def __init__(self, tem_maior_prioridade=None):
        """[SOCIAL-26] Inicializa a heap vazia com comparador opcional."""
        self.dados = []
        if tem_maior_prioridade is None:
            self.tem_maior_prioridade = social_comparar_padrao
        else:
            self.tem_maior_prioridade = tem_maior_prioridade

    def social_vazio(self):
        return len(self.dados) == 0

    def social_tamanho(self):
        return len(self.dados)

    def social_topo(self):
        if len(self.dados) == 0:
            return None
        return self.dados[0]

    def social_subir(self, indice):
        while indice > 0:
            pai = (indice - 1) // 2
            if self.tem_maior_prioridade(self.dados[indice], self.dados[pai]):
                temp = self.dados[indice]
                self.dados[indice] = self.dados[pai]
                self.dados[pai] = temp
                indice = pai
            else:
                break

    def social_descer(self, indice):
        n = len(self.dados)
        while True:
            melhor = indice
            esq = 2 * indice + 1
            dir_idx = 2 * indice + 2

            if esq < n and self.tem_maior_prioridade(self.dados[esq], self.dados[melhor]):
                melhor = esq
            if dir_idx < n and self.tem_maior_prioridade(self.dados[dir_idx], self.dados[melhor]):
                melhor = dir_idx

            if melhor == indice:
                break

            temp = self.dados[indice]
            self.dados[indice] = self.dados[melhor]
            self.dados[melhor] = temp
            indice = melhor

    def social_inserir(self, item):
        self.dados.append(item)
        self.social_subir(len(self.dados) - 1)

    def social_remover_topo(self):
        n = len(self.dados)
        if n == 0:
            return None
        topo = self.dados[0]
        ultimo = self.dados.pop()
        if n > 1:
            self.dados[0] = ultimo
            self.social_descer(0)
        return topo

    def social_substituir_topo(self, item):
        if len(self.dados) == 0:
            self.dados.append(item)
            return None
        antigo = self.dados[0]
        self.dados[0] = item
        self.social_descer(0)
        return antigo

    def social_construir(self, lista):
        self.dados = [item for item in lista]
        indice = (len(self.dados) // 2) - 1
        while indice >= 0:
            self.social_descer(indice)
            indice -= 1

    @staticmethod
    def social_selecionar_top_k(itens, k, eh_melhor):
        if k <= 0:
            return []

        def social_pior_antes(a, b):
            return eh_melhor(b, a)

        heap_min = MonteSocial(social_pior_antes)
        for item in itens:
            if heap_min.social_tamanho() < k:
                heap_min.social_inserir(item)
            elif eh_melhor(item, heap_min.social_topo()):
                heap_min.social_substituir_topo(item)

        invertido = []
        while not heap_min.social_vazio():
            invertido.append(heap_min.social_remover_topo())

        resultado = []
        i = len(invertido) - 1
        while i >= 0:
            resultado.append(invertido[i])
            i -= 1
        return resultado
