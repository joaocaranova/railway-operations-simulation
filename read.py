import csv
from .setup import *

def ler_parametros(dir_in):
	config = {}
	with open(f"{dir_in}/parametros.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			param = linha[0].strip()
			valor = linha[1].strip()
			if valor.isdigit():
				valor = int(valor) # caso seja digito, transforma em int (pois tem 2 valores de horas (str))
			config[param] = valor
	return config

def ler_parque(dir_in):
	parque = Parque()
	with open(f"{dir_in}/parque.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			parque.entrar(linha)
	return parque

def ler_passageiros(dir_in):
	passageiro = Bilheteira()
	with open(f"{dir_in}/passageiros.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			passageiro.entrar(linha)
	return passageiro

def ler_questoes_seguidores(dir_in):
	seguidor = []
	with open(f"{dir_in}/questoes_seguidores.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			passageiro = linha[0].strip() # separa os valores
			seguido = linha[1].strip()
			seguidor.append(Seguidor(passageiro, seguido))
	return seguidor

def ler_viagens(dir_in):
    viagens = []
    with open(f"{dir_in}/viagens.csv", "r", encoding="utf-8") as ficheiro:
        leitor = csv.reader(ficheiro)
        for linha in leitor:
            hora = linha[0].strip() # separa os valores
            tipo = linha[1].strip()
            identificador = linha[2].strip()
            comboio = linha[3].strip() if len(linha) == 4 else None # so funciona se tiverem 4 campos (podem ter so 3 campos)
            viagens.append(Viagem(hora, tipo, identificador, comboio))
    return viagens