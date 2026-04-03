from execucao import executa
import json

def busca_cliente(client_id):
    resp = {
            "ID":None,"Nome":None,"CPF":None,"Renda":None,"UF":None,"Data_Nascimento":None
        }
    params = [int(client_id)]
    query = """SELECT * FROM CLIENTE C WHERE C.ID_CLIENTE = %s"""
    resultado = executa(query = query,params=params,fetch=True)
    print(resultado)
    for i,j in enumerate(resp.keys()):        
        if j == "Renda":
            resp[j] = float(resultado[0][i])
        elif j == "Data_Nascimento":
            resp[j] = resultado[0][i].strftime("%d/%m/%Y")
        else:
            resp[j] = resultado[0][i]
    return resp

def busca_modalidade():
    
    resp = {"ID_MODALIDADE":None,"NOME_MODALIDADE":None,"PORCENTAGEM":None}
    query = """SELECT * FROM MODALIDADE_EMPRESTIMO"""

    resultado = executa(query,fetch=True)

    for modalidade in resultado:
        for i,j in enumerate(resp):
            if j == "PORCENTAGEM":
                resp[i] = float(modalidade[i])
            else:
                resp[i] = modalidade[i]
    print(resp)
            

busca_modalidade()


