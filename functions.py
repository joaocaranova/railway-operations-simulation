import os
from .setup import Movimento, PassageiroProcessado

def hora_para_minutos(hora):
    h, m = hora.split(":")
    return int(h) * 60 + int(m)

def minutos_para_hora(minutos):
    h = minutos // 60
    m = minutos % 60
    return f"{h:02d}:{m:02d}"

def _append_primeiro_error(error_file, msg):
    if not error_file:
        return
    msg = msg.strip()
    if not msg:
        return

    try:
        file_exists = os.path.exists(error_file)
    except OSError:
        file_exists = False

    mode = "a" if file_exists else "w"
    with open(error_file, mode, encoding="utf-8") as f:
        if mode == "a":
            try:
                if os.path.getsize(error_file) > 0:
                    f.write("\n")
            except OSError:
                f.write("\n")
        f.write(msg)

def criar_movimento_chegada(viagem, config):
    t = hora_para_minutos(viagem.hora)
    inicio = t - int(config["duracao_entrada_plataforma"])
    fim = t + int(config["duracao_desembarque"]) + int(config["duracao_plataforma_parque"])
    return Movimento(viagem.hora, "Chegada", viagem.nif_maquinista, viagem.comboio, minutos_para_hora(inicio), minutos_para_hora(fim))

def criar_movimento_partida(viagem, config, error_file, parque):
    comboio = parque.sair()
    if not comboio:
        _append_primeiro_error(error_file, f"Não existem comboios disponíveis para efectuar a partida das {viagem.hora}")
        return None, None

    t = hora_para_minutos(viagem.hora)
    inicio = t - int(config["duracao_embarque"]) - int(config["duracao_plataforma_parque"])
    fim = t + int(config["duracao_entrada_plataforma"])
    return (Movimento(viagem.hora, "Partida", viagem.nif_maquinista, comboio[0], minutos_para_hora(inicio), minutos_para_hora(fim)), comboio)

def colisao(mov1, mov2):
    return hora_para_minutos(mov1.inicio) < hora_para_minutos(mov2.fim) and hora_para_minutos(mov2.inicio) < hora_para_minutos(mov1.fim)

def processar_viagens(viagens, config, error_file, parque):
    movimentos = []
    capacidade_parque = int(config.get("capacidade_do_parque", 999999))

    for viagem in viagens:
        mov = None

        if viagem.tipo == "Chegada":
            mov = criar_movimento_chegada(viagem, config)

            if parque.tamanho() >= capacidade_parque:
                _append_primeiro_error(error_file, f"Parque cheio: não é possível estacionar o comboio {viagem.comboio} na chegada das {viagem.hora}")
                continue
        elif viagem.tipo == "Partida":
            mov, _ = criar_movimento_partida(viagem, config, error_file, parque)
            if mov is None:
                continue
        else:
            _append_primeiro_error(error_file, f"Tipo de viagem desconhecido '{viagem.tipo}'")
            continue

        if movimentos and mov and colisao(movimentos[-1], mov):
            ultimo = movimentos[-1]
            _append_primeiro_error(error_file, f"Colisão entre o comboio {ultimo.comboio} da {ultimo.tipo} e o comboio {mov.comboio} da {mov.tipo}")

        if viagem.tipo == "Chegada":
            parque.entrar([viagem.comboio])

        movimentos.append(mov)

    return movimentos

def processar_passageiros(bilheteira, viagens, config):
    dur_atend = int(config["duracao_atendimento"])
    dur_walk = int(config["duracao_bilheteira_plataforma"])
    dur_embarque = int(config["duracao_embarque"])
    lugares = int(config["numero_de_lugares_vip"])

    partidas = sorted([v.hora for v in viagens if v.tipo == "Partida"], key=hora_para_minutos)
    lugares_disp = {h: lugares for h in partidas}

    # Estado da bilheteira
    abertura_bilheteira = hora_para_minutos(config.get("horario_abertura", "00:00"))

    processados = []
    followers_map = {}

    for row in bilheteira.elements:
        hora_chegada = row[0].strip()
        nome = row[1].strip() if len(row) > 1 else ""
        seguidos = [x.strip() for x in row[2:] if x.strip()]
        followers_map[nome] = seguidos

        t_chegada = hora_para_minutos(hora_chegada)
        inicio_atend = max(t_chegada, abertura_bilheteira)
        fim_atend = inicio_atend + dur_atend
        abertura_bilheteira = fim_atend

        t_plataforma = fim_atend + dur_walk

        # escolher próxima partida possível
        hora_partida = ""
        t_entrada = None
        for h in partidas:
            if lugares_disp[h] <= 0:
                continue
            t_dep = hora_para_minutos(h)
            # instante mais cedo em que pode entrar no comboio (comboio já está na plataforma desde dep-dur_embarque)
            t_entra = max(t_plataforma, t_dep - dur_embarque)
            if t_entra <= t_dep:
                hora_partida = h
                t_entrada = t_entra
                lugares_disp[h] -= 1
                break

        p = PassageiroProcessado(hora_chegada, nome, seguidos, hora_partida, minutos_para_hora(fim_atend), minutos_para_hora(t_plataforma), minutos_para_hora(t_entrada) if t_entrada is not None else "")
        processados.append(p)

    def _build_placar(remover_por):
        tl = []

        st = set()
        for p in processados:
            st.add(p.nome)
            tl.append((p.fim_compra, sorted(st)))

        st = set(p.nome for p in processados)
        por_saida = {}
        for p in processados:
            if not p.hora_partida:
                continue
            key = p.entrada_comboio if remover_por == "entrada_comboio" else p.hora_partida
            if key:
                por_saida.setdefault(key, []).append(p.nome)

        for h in sorted(por_saida.keys(), key=hora_para_minutos):
            for nome in por_saida[h]:
                st.discard(nome)
            tl.append((h, sorted(st)))

        return tl
    placar_timeline = _build_placar("entrada_comboio") # o exemplo_complexo so funciona se for por hora_partida por algum motivo
    return processados, placar_timeline, followers_map
