from fastapi import FastAPI

app =FastAPI() # là je viens de créer notre application API

# maintenant faut créer des routes Get et Post

@app.get("/")
def acceuil():
    return {"message": "hello c'est Monirithm !!"}