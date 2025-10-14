from fastapi import FastAPI
import funcao

#Roda fastapi = cd python -m uvicorn api:app --reload

#Testar as rotas no fastapi
# /docs > documentação swagger
# /roload > documentação Redoc

app = FastAPI(title="Gerenciador de Filmes")

#GET > PEgar/Listar
#POST > Enviar/cadastrar
#PUT > Atualizar
#DELETE > Deletar

#API sempre reorna dados em JSON (chave: valor)

@app.get("/")
def home():
    return {"Mensagem": "Bem-vindo ap gerenciador de filmes"}


@app.get("/filmes")
def catalogo():
    filmes = funcao.listar_movies()
    lista = []
    for filme in filmes:
        lista.append( { "id": filme[0], 
            "titulo": filme[1], 
            "genero": filme[2], 
            "ano": filme[3], 
            "avaliacao":filme[4] 
            })
    return{"filmes": lista }


@app.post("/filmes")
def adicionar_filme(titulo:str, genero: str, ano: int, avaliacao: float):
    funcao.criar_filme(titulo, genero, ano, avaliacao)
    return {"mensagem": "filme cadastrado com sucesso"}
   