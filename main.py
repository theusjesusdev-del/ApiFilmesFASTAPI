from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

import models,schemas
from database import sesionLocal, engine

models.base.metadata.create_all(bind=engine)

app = FastAPI(title= 'API catálogo de filmes')

def get_db():
    db = sesionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
def home():
    return{'mensagem:' 'bem-vindo a API de filmes: '}

@app.post('/filmes',response_model=schemas.Filme)
def criar_filme(filme:schemas.FilmeCreate,db:Session=Depends(get_db)):
    novo_filme = models.filme(**filme.dict())
    db.add(novo_filme)
    db.commit
    db.refresh(novo_filme)
    return novo_filme
