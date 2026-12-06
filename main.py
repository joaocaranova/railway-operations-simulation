from core import *

DEBUG = False # True = Mostra os dados lidos e resultados no terminal; False = Não mostra (é bom para testes)

# Leitura do nome_do_problema.txt, verifica erros
try:
    with open("nome_do_problema.txt", "r", encoding="utf-8") as f:
        nome_problema = f.read().strip()
except FileNotFoundError:
    print("Erro: o ficheiro nome_do_problema.txt não existe.")
    nome_problema = None
except IOError:
    print("Erro ao abrir o ficheiro.")
    nome_problema = None

# Variável para o caminho dos csv's, cria caso não existam
dir_in = f"Input/{nome_problema}"
dir_out = f"Output/{nome_problema}"
os.makedirs(dir_in, exist_ok=True)
os.makedirs(dir_out, exist_ok=True)

# Ficheiro erro.txt (por especificação: vazio se não existirem erros)
error_file = os.path.join(dir_out, "erro.txt")
with open(error_file, "w", encoding="utf-8"):
	pass

# Leitura dos csv's
config = ler_parametros(dir_in)
parque = ler_parque(dir_in)
bilheteira = ler_passageiros(dir_in)
questoes_seguidores = ler_questoes_seguidores(dir_in)
viagens = ler_viagens(dir_in)

# ----- Prints dos dados ----- #
if DEBUG:
	print("\n-----===++#| DADOS |#++===-----")

	print("\n- Config:")
	for c in config:
		print(f"{c}: {config[c]}")

	print("\n- Parque:")
	for c in parque.itens:
		print(c[0])
		
	print("\n- Fila da Bilheteira:")
	for p in bilheteira.elements:
		print(','.join(p))
		
	print("\n- Seguidores:")
	for s in questoes_seguidores:
		print(s)

	print("\n- Viagens:")
	for v in viagens:
		print(v)
# ----- Prints dos dados ----- #

movimentos = processar_viagens(viagens, config, error_file, parque)

passageiros_proc, placar_timeline, followers_map = processar_passageiros(bilheteira, viagens, config)

# Responder às questões de seguidores (true ou false)
respostas_seguidores = []
for q in questoes_seguidores:
	lista = followers_map.get(q.passageiro, [])
	respostas_seguidores.append((q.passageiro, q.seguido, q.seguido in lista))

# ----- Prints dos resultados ----- #
if DEBUG:
	print("\n-----===++#| Resultados |#++===-----")

	print("\n- Parque:")
	for c in parque.itens:
		print(c[0])

	print("\n- Passageiros:")
	for p in passageiros_proc:
		if p.hora_partida:
			print(f"{p.hora_chegada},{p.nome},{p.hora_partida}")
		else:
			print(f"{p.hora_chegada},{p.nome}")

	print("\n- Placar:")
	for hora, nomes in placar_timeline:
		if nomes:
			print(hora + "," + ",".join(sorted(nomes)))
		else:
			print(hora)

	print("\n- Seguidores:")
	for seguidor, seguido, resp in respostas_seguidores:
		print(f"{seguidor},{seguido},{resp}")

	print("\n- Viagens:")
	if movimentos:
		for m in movimentos:
			print(m)
# ----- Prints dos resultados ----- #

escrever_parque(dir_out, parque)
escrever_viagens(dir_out, movimentos)
escrever_passageiros(dir_out, passageiros_proc)
escrever_placar(dir_out, placar_timeline)
escrever_questoes_seguidores(dir_out, respostas_seguidores)

print(f"\nFicheiros de output gerados na pasta: {dir_out}\n")