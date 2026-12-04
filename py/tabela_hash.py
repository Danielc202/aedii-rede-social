# padrão aedlib 2.6



class TabelaDispersaSocial:

    def __init__(self, capacidade_inicial=4099):
        self.capacidade = capacidade_inicial
        self.baldes = [[] for _ in range(self.capacidade)]
        self.tamanho = 0

    def social_calcular_hash(self, chave):
        texto = str(chave)
        hash_val = 5381
        for caractere in texto:
            hash_val = ((hash_val * 33) + ord(caractere)) & 0x7FFFFFFF
        return hash_val % self.capacidade

    def social_eh_primo(self, numero):
        if numero < 2:
            return False
        if numero == 2:
            return True
        if numero % 2 == 0:
            return False
        divisor = 3
        while divisor * divisor <= numero:
            if numero % divisor == 0:
                return False
            divisor += 2
        return True

    def social_proximo_primo(self, numero):
        candidato = numero if numero % 2 != 0 else numero + 1
        while not self.social_eh_primo(candidato):
            candidato += 2
        return candidato

    def social_redimensionar(self):
        baldes_antigos = self.baldes
        self.capacidade = self.social_proximo_primo(self.capacidade * 2)
        self.baldes = [[] for _ in range(self.capacidade)]
        self.tamanho = 0

        for balde in baldes_antigos:
            for par in balde:
                self.social_inserir(par[0], par[1])

    def social_inserir(self, chave, valor):
        if (self.tamanho + 1) / self.capacidade > 0.75:
            self.social_redimensionar()

        indice = self.social_calcular_hash(chave)
        balde = self.baldes[indice]

        for par in balde:
            if par[0] == chave:
                par[1] = valor
                return

        balde.append([chave, valor])
        self.tamanho += 1

    def social_buscar(self, chave):
        indice = self.social_calcular_hash(chave)
        balde = self.baldes[indice]

        for par in balde:
            if par[0] == chave:
                return par[1]
        return None

    def social_contem(self, chave):
        return self.social_buscar(chave) is not None

    def social_remover(self, chave):
        indice = self.social_calcular_hash(chave)
        balde = self.baldes[indice]

        for i in range(len(balde)):
            if balde[i][0] == chave:
                balde.pop(i)
                self.tamanho -= 1
                return True
        return False

    def social_obter_estatisticas(self):
        baldes_usados = 0
        colisoes = 0
        maior_balde = 0
        for balde in self.baldes:
            qtd = len(balde)
            if qtd > 0:
                baldes_usados += 1
                if qtd > 1:
                    colisoes += qtd - 1
                if qtd > maior_balde:
                    maior_balde = qtd
        return [self.tamanho, self.capacidade, baldes_usados, colisoes, maior_balde]
