#conta corrente Bancária - FatApi
#Gerenciar saques e depósitos de clientes



#imports
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel, Field


#inicializa o fastapi
app = FastAPI(title="Conta Bancaria - Conta Corrente")

#Adicionar clientes
db_clientes = {
    "Joao": 500,
    "Maria": 0,
    "Pedro": 0,
}

#criar uma classe pas as movimentações (saques e depósitos) OBS: usar pydantic (para não acontecer erros)
class Movimentacao(BaseModel):
    cliente: str = Field(..., description="Nome do cliente")
    valor: float = Field(..., gt=0, description="Valor da movimentacao")

#craiar um endpoint HOME (raiz)
@app.get("/")
def read_root():
    return{"message": "Conta Bancária - Conta corrente"}


#Criar um endpoint para consultar o saldo
@app.post("/saldo")
def saldo(cliente: str):
    return{"message": f"Saldo do cliente {cliente} é {db_clientes[cliente]}"}


#Criar um endpoint para realizar saques
@app.post("/saque")
def saque(movimentacao: Movimentacao):
    db_clientes[movimentacao.cliente] -= movimentacao.valor
    return{"message": f"Saque do cliente {movimentacao.cliente} é {db_clientes[movimentacao.cliente]}"}

#Criar um endpoint para realizar depósitos
@app.post("/deposito")
def saque(movimentacao: Movimentacao):
    db_clientes[movimentacao.cliente] += movimentacao.valor
    return{"message": f"Deposito do cliente {movimentacao.cliente} é {db_clientes[movimentacao.cliente]}"}


# RUN
if __name__ == "__main__":
    uvicorn.run("exemplo2:app", host="0.0.0.0", port=10000, reload=True)