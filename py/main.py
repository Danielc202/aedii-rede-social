# padrão aedlib 2.6


import aedlib  # biblioteca base do projeto (obrigatória - não remova)
from rede_social import RedeSocial


def social_exibir_seaparador(titulo=""):
    linha = "=" * 70
    if titulo:
        print(f"\n{linha}\n>>> {titulo}\n{linha}")
    else:
        print(linha)


def social_exibir_ajuda():
    social_exibir_seaparador("REDE SOCIAL AED II - MENU DE COMANDOS")
    print("Escolha uma opção pelo número OU digite o comando diretamente:\n")
    print("  1) BUSCAR @usuario             - Dados do usuário (Tabela Hash)")
    print("  2) SUGERIR @usuario k          - Sugestões de conexões (Grafo + Heap)")
    print("  3) COMUNIDADES                 - Componentes conexos e isolados (BFS)")
    print("  4) POSTS_ENTRE data1 data2     - Posts no intervalo em ordem cronológica (AVL)")
    print("  5) TOP_SEGUIDOS k              - Top k usuários com mais seguidores (Heap)")
    print("  6) TOP_CURTIDOS k              - Top k posts com mais curtidas (Heap)")
    print("  7) RANKING [@usuario]          - Ranking de engajamento O(n log n) (Merge Sort)")
    print("  8) AJUDA                       - Mostrar este menu novamente")
    print("  0) SAIR                        - Encerrar o programa")
    social_exibir_seaparador()


def social_ler_inteiro(texto):
    limpo = texto.strip()
    if not limpo:
        return None
    if limpo[0] == "-" and limpo[1:].isdigit():
        return int(limpo)
    if limpo.isdigit():
        return int(limpo)
    return None


def social_cmd_buscar(rede, arroba):
    if not arroba:
        print("Informe um @usuario válido.")
        return
    resultado = rede.social_buscar_usuario(arroba)
    if resultado is None:
        print(f"Usuário '{rede.social_normalizar_usuario(arroba)}' não encontrado na rede.")
        return

    usuario, seguindo, seguidores = resultado
    engajamento = seguidores * 2 + usuario.soma_curtidas
    print(f"Usuário:          {usuario.usuario} (ID: {usuario.id})")
    print(f"Nome:             {usuario.nome}")
    print(f"Data de cadastro: {usuario.data_cadastro}")
    print(f"Seguindo:         {seguindo}")
    print(f"Seguidores:       {seguidores}")
    print(f"Posts publicados: {usuario.total_posts}")
    print(f"Curtidas totais:  {usuario.soma_curtidas}")
    print(f"Engajamento:      {engajamento}")


def social_cmd_sugerir(rede, arroba, k):
    if k is None or k <= 0:
        print("Valor de k inválido. Informe um número inteiro positivo.")
        return
    usuario, sugestoes = rede.social_sugerir(arroba, k)
    if usuario is None:
        print(f"Usuário '{rede.social_normalizar_usuario(arroba)}' não encontrado na rede.")
        return

    print(f"Sugestões para {usuario.usuario} ({usuario.nome}) [solicitado k={k}]:")
    if len(sugestoes) == 0:
        print("Nenhum candidato disponível a distância 2 (usuário sem conexões elegíveis).")
        return

    for pos in range(len(sugestoes)):
        comuns, cand = sugestoes[pos]
        print(f"  {pos + 1:2d}. {cand.usuario:<24} | {cand.nome:<25} | conexões em comum: {comuns}")

    if len(sugestoes) < k:
        print(f"Observação: apenas {len(sugestoes)} candidato(s) elegível(is) encontrado(s) (menor que k={k}).")


def social_cmd_comunidades(rede):
    tamanhos, isolados = rede.social_comunidades()
    print(f"Total de comunidades (componentes conexos): {len(tamanhos)}")
    print(f"Usuários totalmente isolados (grau 0):      {isolados}")
    print("\nTamanho de cada comunidade (da maior para a menor):")
    for idx in range(len(tamanhos)):
        print(f"  Comunidade {idx + 1:3d}: {tamanhos[idx]} usuário(s)")


def social_cmd_posts_entre(rede, data1, data2):
    posts, valido, erro = rede.social_posts_entre(data1, data2)
    if not valido:
        print(erro)
        return

    print(f"Posts entre {data1} e {data2} (inclusive): {len(posts)} encontrado(s)")
    if len(posts) == 0:
        print("Nenhum post publicado nesse intervalo de datas.")
        return

    for post in posts:
        autor = rede.social_obter_usuario_por_id(post.autor_id)
        arroba_autor = autor.usuario if autor is not None else f"id:{post.autor_id}"
        print(f"  [{post.data}] (ID {post.id:5d}) {arroba_autor:<22} | curtidas: {post.curtidas:4d} | {post.texto}")
    print(f"Total de posts encontrados: {len(posts)}")


def social_cmd_top_seguidos(rede, k):
    if k is None or k <= 0:
        print("Valor de k inválido. Informe um número inteiro positivo.")
        return
    top = rede.social_top_seguidos(k)
    print(f"Top {len(top)} usuário(s) com mais seguidores (solicitado k={k}):")
    for pos in range(len(top)):
        qtd_seg, usuario = top[pos]
        print(f"  {pos + 1:2d}. {usuario.usuario:<24} | {usuario.nome:<25} | seguidores: {qtd_seg}")


def social_cmd_top_curtidos(rede, k):
    if k is None or k <= 0:
        print("Valor de k inválido. Informe um número inteiro positivo.")
        return
    top = rede.social_top_curtidos(k)
    print(f"Top {len(top)} post(s) com mais curtidas (solicitado k={k}):")
    for pos in range(len(top)):
        post = top[pos]
        autor = rede.social_obter_usuario_por_id(post.autor_id)
        arroba_autor = autor.usuario if autor is not None else f"id:{post.autor_id}"
        nome_autor = autor.nome if autor is not None else "Desconhecido"
        print(
            f"  {pos + 1:2d}. [{post.data}] {post.curtidas:4d} curtidas | "
            f"{arroba_autor} ({nome_autor}) | {post.texto}"
        )


def social_cmd_ranking(rede, arroba_consulta=""):
    ranking = rede.social_ranking_engajamento()
    limite = 20 if len(ranking) >= 20 else len(ranking)
    print(f"Top {limite} do Ranking de Engajamento (total avaliado: {len(ranking)} usuários):")
    print("  Pos | @usuario                 | Nome                      | Seg | Curtidas | Engajamento")
    print("  " + "-" * 86)
    for idx in range(limite):
        eng, seg, curt, usuario = ranking[idx]
        print(f"  {idx + 1:3d} | {usuario.usuario:<24} | {usuario.nome:<25} | {seg:3d} | {curt:8d} | {eng:11d}")

    if arroba_consulta:
        pos_info = rede.social_posicao_usuario_ranking(ranking, arroba_consulta)
        if pos_info is None:
            print(f"\nUsuário '{rede.social_normalizar_usuario(arroba_consulta)}' não encontrado no ranking.")
        else:
            pos, dados = pos_info
            eng, seg, curt, usuario = dados
            print(
                f"\nPosição de {usuario.usuario} ({usuario.nome}): "
                f"{pos}º lugar de {len(ranking)} | "
                f"seguidores={seg}, curtidas={curt}, engajamento={eng}"
            )


def social_executar_linha(rede, linha):
    partes = linha.strip().split()
    if len(partes) == 0:
        return True

    cmd = partes[0].upper()

    if cmd == "0" or cmd == "SAIR" or cmd == "EXIT":
        print("Encerrando o sistema da Rede Social. Até logo!")
        return False

    if cmd == "8" or cmd == "AJUDA" or cmd == "HELP":
        social_exibir_ajuda()
        return True

    if cmd == "1":
        arroba = input("Digite o @usuario: ").strip()
        social_cmd_buscar(rede, arroba)
        return True
    if cmd == "BUSCAR":
        if len(partes) < 2:
            print("Uso: BUSCAR @usuario")
        else:
            social_cmd_buscar(rede, partes[1])
        return True

    if cmd == "2":
        arroba = input("Digite o @usuario: ").strip()
        k = social_ler_inteiro(input("Digite a quantidade k de sugestões: "))
        social_cmd_sugerir(rede, arroba, k)
        return True
    if cmd == "SUGERIR":
        if len(partes) < 3:
            print("Uso: SUGERIR @usuario k")
        else:
            social_cmd_sugerir(rede, partes[1], social_ler_inteiro(partes[2]))
        return True

    if cmd == "3" or cmd == "COMUNIDADES":
        social_cmd_comunidades(rede)
        return True

    if cmd == "4":
        data1 = input("Data inicial (AAAA-MM-DD): ").strip()
        data2 = input("Data final (AAAA-MM-DD): ").strip()
        social_cmd_posts_entre(rede, data1, data2)
        return True
    if cmd == "POSTS_ENTRE":
        if len(partes) < 3:
            print("Uso: POSTS_ENTRE data1 data2 (formato AAAA-MM-DD)")
        else:
            social_cmd_posts_entre(rede, partes[1], partes[2])
        return True

    if cmd == "5":
        k = social_ler_inteiro(input("Digite o valor de k para TOP_SEGUIDOS: "))
        social_cmd_top_seguidos(rede, k)
        return True
    if cmd == "TOP_SEGUIDOS":
        if len(partes) < 2:
            print("Uso: TOP_SEGUIDOS k")
        else:
            social_cmd_top_seguidos(rede, social_ler_inteiro(partes[1]))
        return True

    if cmd == "6":
        k = social_ler_inteiro(input("Digite o valor de k para TOP_CURTIDOS: "))
        social_cmd_top_curtidos(rede, k)
        return True
    if cmd == "TOP_CURTIDOS":
        if len(partes) < 2:
            print("Uso: TOP_CURTIDOS k")
        else:
            social_cmd_top_curtidos(rede, social_ler_inteiro(partes[1]))
        return True

    if cmd == "7":
        arroba = input("Consultar posição de um @usuario (opcional, Enter para pular): ").strip()
        social_cmd_ranking(rede, arroba)
        return True
    if cmd == "RANKING":
        arroba = partes[1] if len(partes) >= 2 else ""
        social_cmd_ranking(rede, arroba)
        return True

    print(f"Comando desconhecido: '{linha.strip()}'. Digite AJUDA ou 8 para ver as opções.")
    return True


def main():
    usuarios, seguidores, posts = aedlib.social_carregar_dados()
    # usuarios:   [id, usuario, nome, data_cadastro]
    # seguidores: [seguidor, seguido]
    # posts:      [id, autor, data, curtidas, texto]

    print(f"Usuários carregados:  {len(usuarios)}")
    print(f"Conexões carregadas:  {len(seguidores)}")
    print(f"Posts carregados:     {len(posts)}")

    rede = RedeSocial()
    rede.social_carregar(usuarios, seguidores, posts)

    social_exibir_ajuda()

    while True:
        try:
            entrada = input("\nComando> ")
        except EOFError:
            break
        except KeyboardInterrupt:
            print("\nInterrompido pelo usuário.")
            break

        if not social_executar_linha(rede, entrada):
            break


if __name__ == "__main__":
    main()
