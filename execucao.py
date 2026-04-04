from db import db

def executa(query,params=False,fetch=False):
    cursor = db.cursor()

    try:
        cursor.execute(query, params or ())

        if fetch:
            resultado = cursor.fetchall()
            # resultado = []
            # for x in cursor.fetchone():
            #     resultado.append(x)
            
        else:
            resultado = None
            db.commit()
            print("DML executado com sucesso!")

        return resultado
    except Exception as error:
        db.rollback()
        print(f"Erro de execução: {error}" )

    finally:
        cursor.close()
        # db.close()