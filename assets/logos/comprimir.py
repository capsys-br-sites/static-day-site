import os
from PIL import Image

pasta = "."

# Limite máximo de largura/altura em pixels (bom para logos em sites).
# Mude para None se não quiser redimensionar, apenas comprimir.
MAX_DIMENSAO = 800

total_antes = 0
total_depois = 0
contador = 0

for nome in sorted(os.listdir(pasta)):
    if not nome.lower().endswith(".png"):
        continue

    caminho = os.path.join(pasta, nome)
    tamanho_antes = os.path.getsize(caminho)
    total_antes += tamanho_antes

    with Image.open(caminho) as img:
        # Redimensiona proporcionalmente apenas se for maior que MAX_DIMENSAO
        if MAX_DIMENSAO and (img.width > MAX_DIMENSAO or img.height > MAX_DIMENSAO):
            img.thumbnail((MAX_DIMENSAO, MAX_DIMENSAO), Image.Resampling.LANCZOS)

        # Salva otimizando o PNG (mantém a transparência)
        img.save(caminho, format="PNG", optimize=True, compress_level=9)

    tamanho_depois = os.path.getsize(caminho)
    total_depois += tamanho_depois
    contador += 1

    economia = ((tamanho_antes - tamanho_depois) / tamanho_antes) * 100 if tamanho_antes else 0
    print(f"{nome}: {tamanho_antes/1024:.1f} KB -> {tamanho_depois/1024:.1f} KB (-{economia:.1f}%)")

economia_total = ((total_antes - total_depois) / total_antes) * 100 if total_antes else 0
print("-" * 45)
print(f"Concluído! {contador} imagens comprimidas.")
print(f"Total: {total_antes/1024/1024:.2f} MB -> {total_depois/1024/1024:.2f} MB (-{economia_total:.1f}%)")