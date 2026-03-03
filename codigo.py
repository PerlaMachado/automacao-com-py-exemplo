# Passo 1: entrar no sistema.
# Passo 2: fazer login.
# Passo 3: Abrir a base de dados.
# Passo 4: Cadastrar 1 produto.
# Passo 5: Repetir o passo 4 até acabar a lista.

import pyautogui # biblioteca de automação
import time # biblioteca de tempo

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.PAUSE = 0.5 # Tempo de pausa entre as ações
pyautogui.press("win") # clica na tecla do Windows
pyautogui.write("chrome") # digita ("Chrome)"
time.sleep(5) # Pausa de 1 seg.
pyautogui.press("enter")
time.sleep(10)
pyautogui.click(x=460, y=79)
pyautogui.write(link)
pyautogui.press("enter") # Clica na tecla Enter
time.sleep (10)
pyautogui.click(x=787, y=465)
pyautogui.write("perlamppn")
pyautogui.press("tab") # Passar para o botão
pyautogui.write("1234567")
time.sleep (2)
pyautogui.press("tab")
pyautogui.press("enter")


import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    # Cadastrar um produto
    pyautogui.click(x=675, y=327)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    # Marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    # Tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    # Categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    # Preço
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")
    # Custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    # OBS
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan": # Verificar se tem algo escrito em obs.
        pyautogui.write(obs)
    pyautogui.press("tab") # Passar para o botão de enviar

    pyautogui.press("enter") 

    pyautogui.scroll(2000) # Voltar para o ínicio da tela.

# Repetir para todos os produtos.






