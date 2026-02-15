from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.get("/hello-world")
def read_hello_world():
    return {"message": "Hello World"}
