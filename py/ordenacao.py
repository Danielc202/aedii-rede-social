# padrão aedlib 2.6



class OrdenadorSocial:

    def social_merge_sort(self, lista, vem_antes):
        n = len(lista)
        if n <= 1:
            return [item for item in lista]

        meio = n // 2
        esquerda = self.social_merge_sort(lista[:meio], vem_antes)
        direita = self.social_merge_sort(lista[meio:], vem_antes)
        return self.social_intercalar(esquerda, direita, vem_antes)

    def social_marge_sort(self, lista, vem_antes):
        return self.social_merge_sort(lista, vem_antes)

    def social_intercalar(self, esquerda, direita, vem_antes):
        resultado = []
        i = 0
        j = 0
        tam_esq = len(esquerda)
        tam_dir = len(direita)

        while i < tam_esq and j < tam_dir:
            if vem_antes(direita[j], esquerda[i]):
                resultado.append(direita[j])
                j += 1
            else:
                resultado.append(esquerda[i])
                i += 1

        while i < tam_esq:
            resultado.append(esquerda[i])
            i += 1

        while j < tam_dir:
            resultado.append(direita[j])
            j += 1

        return resultado
