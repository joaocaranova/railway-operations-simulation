import csv

def escrever_parque(dir_out, parque):
	with open(f"{dir_out}/parque.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for item in parque.itens:
			escritor.writerow(item)

def escrever_passageiros(dir_out, passageiro):
	with open(f"{dir_out}/passageiros.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for p in passageiro:
			escritor.writerow([p.hora_chegada, p.nome, p.hora_partida])

def escrever_placar(dir_out, placar):
	with open(f"{dir_out}/placar.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for hora, nomes in placar:
			escritor.writerow([hora] + nomes)

def escrever_questoes_seguidores(dir_out, respostas):
	with open(f"{dir_out}/questoes_seguidores.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for seguidor, seguido, val in respostas:
			escritor.writerow([seguidor, seguido, str(val)])

def escrever_viagens(dir_out, viagem):
	with open(f"{dir_out}/viagens.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for v in viagem:
			escritor.writerow([v.hora, v.tipo, v.nif_maquinista, v.comboio])