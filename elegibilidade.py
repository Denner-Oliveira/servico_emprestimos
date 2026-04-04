from flask import Flask,request
from busca import busca_cliente,busca_modalidade
from datetime import datetime,date
from dateutil.relativedelta import relativedelta
import json

# RODAR APP -> flask --app elegibilidade run

app = Flask("Emprestimo")

def verifica_elegibilidade(renda,idade,uf):
    loans = []
    modalidades = busca_modalidade()
    if renda <= 3000:
        loans.append({
            "type":modalidades[0][0],
            "interest_rate":float(modalidades[0][1])
        })
        loans.append({
            "type":modalidades[2][0],
            "interest_rate":float(modalidades[2][1])
        })
        # loans.append(modalidades[0])
        # loans.append(modalidades[2])
    elif renda > 3000.00 and renda < 5000.00 and idade < 30 and uf == 'SP':
        loans.append({
            "type":modalidades[0][0],
            "interest_rate":float(modalidades[0][1])
        })
        loans.append({
            "type":modalidades[2][0],
            "interest_rate":float(modalidades[2][1])
        })
        # loans.append(modalidades[0])
        # loans.append(modalidades[2])
    elif renda >= 5000.00:  
        loans.append({
            "type":modalidades[1][0],
            "interest_rate":float(modalidades[1][1])
        })
        # loans.append(modalidades[1])            
    return loans

@app.route('/costumer-loans',methods = ["POST"])
def elegibilidade():

    req = request.json
    cliente = busca_cliente(req["client_id"])
    print(cliente)
    if cliente:
        data_nascimento = date.fromisoformat(datetime.strptime(cliente["Data_Nascimento"], "%d/%m/%Y").strftime("%Y-%m-%d"))
        idade = relativedelta(date.today(),data_nascimento)
        loans = verifica_elegibilidade(cliente["Renda"],idade.years,cliente["UF"])

        resposta = {
            "costumer":cliente["Nome"],
            "loans":loans
        }
        return json.dumps(resposta,sort_keys=False,indent=4)#resposta
    else:
        return "cliente não encontrado"    