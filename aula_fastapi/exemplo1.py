from fastapi import FastAPI
import uvicorn

app = FastAPI(
    title="FastAPI ASIMOV",
    description="Este é o exemplo 01 da Aula 03 da Asimov",
    version="0.1.0",
    contact={
        "name": "Paulo Soares",
        "email": "teste@novare.com.br"
    }
)


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/hello/{name}")
def read_hello_name(name:str):
    return{"message": f"Hello: {name}"}


if __name__ == "__main__":
    uvicorn.run("exemplo1:app", host="0.0.0.0", port=8000, reload=True)