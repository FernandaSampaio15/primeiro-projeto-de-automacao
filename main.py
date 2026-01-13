import pyautogui #Importa biblioteca
import time
import pandas


pyautogui.PAUSE = 0.5 #Intervalo entre as ações
pyautogui.FAILSAFE = True #Garante que ele esteja ligado pra parar a automação

#Abrir o browser
pyautogui.press("win")
pyautogui.write("firefox")
pyautogui.press("enter")
time.sleep(2)

#Entrar no site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(6)

#Fazer login
pyautogui.click(x=923, y=372)
pyautogui.write("meuemail123@gmail.com")
pyautogui.press("tab")
pyautogui.write("senhadificil123")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(6)

#Cadastrar
tabela = pandas.read_csv(r"C:\Users\nanda\Documents\Projetos\PY\produtos.csv")

for linha in tabela.index:

    pyautogui.click(x=874, y=258)

    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")
    pyautogui.scroll(5000)
#Repetir