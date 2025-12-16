

# Pegar todos os atores - fetch()
# fet

# uvicorn main:app --reload

# http://127.0.0.1:8000/actor



from fastapi import FastAPI
import asyncpg
from pydantic import BaseModel
from datetime import datetime


app = FastAPI()

async def get_db_connection():

    return await asyncpg.connect(
        user="postgres",
        password="123",
        database="s",
        host="localhost"

    )

class Actor(BaseModel):
    actor_id: int
    first_name: str
    last_name: str
    last_update: datetime

class ActorUpdate(BaseModel):
    first_name: str
    last_name: str

 
@app.get("/itens")
async def test_connection():
    conn = await get_db_connection()
    await conn.close()
    return {"message":"Conexão com o PostgreSQL bem vindo"}


@app.post("/actor")
async def create_actor(actor: Actor):
    conn = await get_db_connection()
    await conn.execute( "INSERT INTO actor (actor_id, first_name,last_name, last_update) VALUES ($1, $2, $3, $4)", actor.actor_id, actor.first_name, actor.last_name, actor.last_update
)
    await conn.close()
    return {"message": "Ator criado com sucesso!"}

@app.get("/actors")
async def get_actors():
    conn = await get_db_connection()
    rows = await conn.fetch("SELECT * FROM actor")
    await conn.close()
    actors = []
    for row in rows:
        actors.append(f"ID: {row['actor_id']}, Nome: {row['first_name']}")
    return {"users": actors}


@app.put("/actor/{actor_id}")
async def update_actor(actor_id: int, actor_data: ActorUpdate):
    conn = await get_db_connection()
# Executar atualização
    result = await conn.execute(
    """
    UPDATE actor
    SET first_name = $1, last_name = $2, last_update = NOW()
    WHERE actor_id = $3
    """,
    actor_data.first_name, actor_data.last_name, actor_id
)
    await conn.close()
    # Verificar se a atualização afetou algum registro
    if result == "UPDATE 1":
        return {"message": f"Atores atualizados com sucesso! ID do ator: {actor_id}"}
    else:
        return {"message": "Ator não foi atualizado"}

@app.delete("/actor/{actor_id}")
async def delete_actor(actor_id: int):
    conn = await get_db_connection()
    # Executar deleção
    result = await conn.execute(
    "DELETE FROM actor WHERE actor_id = $1", actor_id
)
    await conn.close()
    # Verificar se a deleção afetou algum registro
    if result == "DELETE 1":
        return {"message": f"Ator deletado com sucesso! ID do ator: {actor_id}"}
    else:
        return {"message": "Ator não foi deletado"}


# from fastapi import FastAPI
# from typing import List, Dict
# from pydantic import BaseModel
# # Cria a instância principal da aplicação FastAPI
# app = FastAPI()

# class Item(BaseModel):
#     nome: str
#     preco: float


# # "Banco de dados" temporário em memória (lista de dicionários)
# # Obs: os dados somem quando o servidor é reiniciado
# database: List[Dict] = []
# {
#     "nome": "Samuel"
# }
# # Rota para criar (adicionar) um novo item
# @app.post("/itens/")
# async def create_item(item: Item):
#     # Adiciona o item enviado pelo cliente à lista
#     database.append(item.dict())

#     # Retorna uma mensagem de sucesso e o item criado
#     return {"message": "Item criado com sucesso", "item": item}

# # Rota para listar todos os itens já criados
# @app.get("/itens/")
# async def get_items():
#     # Retorna todos os itens armazenados na lista
#     return {"itens": database}


# # 2. Rode o servidor (se o arquivo se chamar main.py):
# #    uvicorn main:app --reload
# #
# # 3. Acesse no navegador:
# #    http://127.0.0.1:8000/docs
# #    (lá dá pra testar o POST e o GET facilmente)
