from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username == "Ang" and form_data.password == "11092003":
        return {
            "access_token": "este_es_un_token_de_prueba_123", 
            "token_type": "bearer"
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, 
        detail="Usuario o clave incorrectas"
    )



@app.get("/tareas-privadas")
def leer_tareas(token: str = Depends(oauth2_scheme)):
    return {
        "Token recibido": token, 
        "tareas": ["Estudiar", "Cortar el monte", "Buscar comida"]
    }

