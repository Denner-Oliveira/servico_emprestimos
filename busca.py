from execucao import executa
import json

def busca_cliente(client_id):
    
    params = [int(client_id)]
    query = """SELECT * FROM CLIENTE C WHERE C.ID_CLIENTE = %s"""
    resultado = executa(query = query,params=params,fetch=True)
    if resultado:
        resp = { "ID":None,"Nome":None,"CPF":None,"Renda":None,"UF":None,"Data_Nascimento":None}
        for i,j in enumerate(resp.keys()):        
            if j == "Renda":
                resp[j] = float(resultado[0][i])
            elif j == "Data_Nascimento":
                resp[j] = resultado[0][i].strftime("%d/%m/%Y")
            else:
                resp[j] = resultado[0][i]
        return resp
    else:
        return None    

def busca_modalidade():
    
    query = """SELECT NO_MODALIDADE, PORCENTAGEM_JUROS FROM MODALIDADE_EMPRESTIMO ORDER BY MODALIDADE_EMPRESTIMO.ID_MODALIDADE"""

    resultado = executa(query,fetch=True)

    return resultado

busca_cliente(1)