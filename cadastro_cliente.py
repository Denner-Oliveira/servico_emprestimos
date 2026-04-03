from execucao import executa
from datetime import datetime

cliente = ['nome','cpf','renda','uf','data_nascimento',]
params = []

for i in cliente:
    if i == "data_nascimento":
        data = input(f"Digite {i}: ")
        data_formatada = datetime.strptime(data, "%d/%m/%Y").strftime("%Y-%m-%d")
        params.append(data_formatada)    
    elif i == "renda":
        # renda = 
        renda = float(input(f"Digite {i}: "))
        params.append(renda)
    else:    
        params.append(input(f"Digite {i}: "))

query = """
            INSERT INTO CLIENTE VALUES(
            NULL,
            %s,
            %s,
            %s,
            %s,
            %s)
"""

executa(query=query,params=params)