# padrão aedlib 2.6


from arvore_avl import ArvoreAVLSocial
from grafo import GrafoSocial
from heap import MonteSocial
from ordenacao import OrdenadorSocial
from tabela_hash import TabelaDispersaSocial


class UsuarioSocial:

    def __init__(self, id_usuario, usuario, nome, data_cadastro):
        self.id = id_usuario
        self.usuario = usuario
        self.nome = nome
        self.data_cadastro = data_cadastro
        self.total_posts = 0
        self.soma_curtidas = 0


class PostSocial:

    def __init__(self, id_post, autor_id, data, curtidas, texto):
        self.id = id_post
        self.autor_id = autor_id
        self.data = data
        self.curtidas = curtidas
        self.texto = texto


class RedeSocial:

    def __init__(self):
        self.tabela_usuarios = TabelaDispersaSocial()
        self.usuarios_por_id = []
        self.lista_usuarios = []
        self.lista_posts = []
        self.grafo = GrafoSocial()
        self.arvore_posts = ArvoreAVLSocial()
        self.ordenador = OrdenadorSocial()

    def social_carregar(self, usuarios_raw, seguidores_raw, posts_raw):
        max_id = 0
        for linha in usuarios_raw:
            uid = int(linha[0])
            if uid > max_id:
                max_id = uid

        self.usuarios_por_id = [None for _ in range(max_id + 1)]
        self.grafo = GrafoSocial(max_id)

        for linha in usuarios_raw:
            uid = int(linha[0])
            arroba = linha[1]
            nome = linha[2]
            data_cadastro = linha[3]
            usuario = UsuarioSocial(uid, arroba, nome, data_cadastro)
            self.usuarios_por_id[uid] = usuario
            self.lista_usuarios.append(usuario)
            self.tabela_usuarios.social_inserir(arroba, usuario)
            self.grafo.social_adicionar_vertice(uid)

        for linha in seguidores_raw:
            seguidor_id = int(linha[0])
            seguido_id = int(linha[1])
            self.grafo.social_adicionar_aresta(seguidor_id, seguido_id)

        for linha in posts_raw:
            pid = int(linha[0])
            autor_id = int(linha[1])
            data = linha[2]
            curtidas = int(linha[3])
            texto = linha[4]
            post = PostSocial(pid, autor_id, data, curtidas, texto)
            self.lista_posts.append(post)
            self.arvore_posts.social_inserir(data, post)

            if 0 <= autor_id < len(self.usuarios_por_id) and self.usuarios_por_id[autor_id] is not None:
                autor = self.usuarios_por_id[autor_id]
                autor.total_posts += 1
                autor.soma_curtidas += curtidas

    def social_normalizar_usuario(self, arroba):
        limpo = arroba.strip()
        if limpo and limpo[0] != "@":
            return "@" + limpo
        return limpo

    def social_obter_usuario_por_id(self, id_usuario):
        if 0 <= id_usuario < len(self.usuarios_por_id):
            return self.usuarios_por_id[id_usuario]
        return None

    def social_buscar_usuario(self, arroba):
        chave = self.social_normalizar_usuario(arroba)
        usuario = self.tabela_usuarios.social_buscar(chave)
        if usuario is None:
            return None
        seguindo = self.grafo.social_contar_seguindo(usuario.id)
        seguidores = self.grafo.social_contar_seguidores(usuario.id)
        return [usuario, seguindo, seguidores]

    def social_sugerir(self, arroba, k):
        chave = self.social_normalizar_usuario(arroba)
        usuario = self.tabela_usuarios.social_buscar(chave)
        if usuario is None:
            return [None, []]
        sugestoes = self.grafo.social_sugerir_conexoes(usuario.id, k, self.usuarios_por_id)
        return [usuario, sugestoes]

    def social_comunidades(self):
        return self.grafo.social_encontrar_comunidades()

    def social_validar_data(self, data_str):
        if len(data_str) != 10:
            return False
        if data_str[4] != "-" or data_str[7] != "-":
            return False
        ano_str = data_str[0:4]
        mes_str = data_str[5:7]
        dia_str = data_str[8:10]
        if not (ano_str.isdigit() and mes_str.isdigit() and dia_str.isdigit()):
            return False
        mes = int(mes_str)
        dia = int(dia_str)
        if mes < 1 or mes > 12 or dia < 1 or dia > 31:
            return False
        return True

    def social_posts_entre(self, data1, data2):
        if not self.social_validar_data(data1) or not self.social_validar_data(data2):
            return [[], False, "Formato de data inválido. Use AAAA-MM-DD (ex.: 2025-05-01)."]
        if data1 > data2:
            return [[], False, f"Intervalo invertido: {data1} é posterior a {data2}."]
        posts = self.arvore_posts.social_buscar_intervalo(data1, data2)
        return [posts, True, ""]

    def social_top_seguidos(self, k):
        if k <= 0:
            return []

        itens = []
        for usuario in self.lista_usuarios:
            qtd_seg = self.grafo.social_contar_seguidores(usuario.id)
            itens.append([qtd_seg, usuario])

        def social_eh_melhor_seguido(a, b):
            if a[0] != b[0]:
                return a[0] > b[0]
            return a[1].usuario < b[1].usuario

        return MonteSocial.social_selecionar_top_k(itens, k, social_eh_melhor_seguido)

    def social_top_curtidos(self, k):
        if k <= 0:
            return []

        def social_eh_melhor_post(a, b):
            if a.curtidas != b.curtidas:
                return a.curtidas > b.curtidas
            return a.id < b.id

        return MonteSocial.social_selecionar_top_k(self.lista_posts, k, social_eh_melhor_post)

    def social_ranking_engajamento(self):
        entradas = []
        for usuario in self.lista_usuarios:
            seguidores = self.grafo.social_contar_seguidores(usuario.id)
            engajamento = seguidores * 2 + usuario.soma_curtidas
            entradas.append([engajamento, seguidores, usuario.soma_curtidas, usuario])

        def social_vem_antes_ranking(a, b):
            if a[0] != b[0]:
                return a[0] > b[0]
            return a[3].usuario < b[3].usuario

        return self.ordenador.social_merge_sort(entradas, social_vem_antes_ranking)

    def social_posicao_usuario_ranking(self, ranking, arroba):
        chave = self.social_normalizar_usuario(arroba)
        usuario = self.tabela_usuarios.social_buscar(chave)
        if usuario is None:
            return None
        for idx in range(len(ranking)):
            if ranking[idx][3].id == usuario.id:
                return [idx + 1, ranking[idx]]
        return None
