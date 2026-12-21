import os
import re

# Pasta atual (onde o script está)
pasta = "."

# Filtra apenas arquivos .png cujo nome seja um número (ex: 1.png, 56.png)
arquivos = []
for nome in os.listdir(pasta):
    match = re.fullmatch(r"(\d+)\.png", nome)
    if match:
        arquivos.append((int(match.group(1)), nome))

# Ordena numericamente (1, 2, 3, ..., 56)
arquivos.sort(key=lambda x: x[0])

if not arquivos:
    print("Nenhuma imagem numerada (.png) encontrada.")
    exit()

# Lista apenas os nomes originais na ordem crescente
nomes_originais = [nome for _, nome in arquivos]
# Lista dos novos nomes na ordem decrescente
nomes_invertidos = list(reversed(nomes_originais))

# Etapa 1: Renomeia para nomes temporários para evitar sobrescrita
nomes_temp = []
for nome in nomes_originais:
    temp = f"__temp_{nome}"
    os.rename(os.path.join(pasta, nome), os.path.join(pasta, temp))
    nomes_temp.append(temp)

# Etapa 2: Renomeia dos temporários para os nomes finais invertidos
for temp, novo_nome in zip(nomes_temp, nomes_invertidos):
    os.rename(os.path.join(pasta, temp), os.path.join(pasta, novo_nome))

print(f"Concluído! {len(arquivos)} imagens foram invertidas com sucesso.")
print(f"Exemplo: {nomes_originais[0]} <-> {nomes_invertidos[0]}")