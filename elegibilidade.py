from flask import Flask,request
from busca import busca_cliente

app = Flask("Emprestimo")

@app.route('/costumer-loans',methods = ["POST"])
def elegibilidade():

    req = request.json
    resposta = busca_cliente(req["client_id"])
    print(resposta)
    
    # json.dumps(resp,indent=4)
    return resposta