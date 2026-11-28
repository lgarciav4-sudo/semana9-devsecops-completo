"""Aplicacion de demostracion para escaneo DevSecOps. No usar como sistema productivo."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.responses import HTMLResponse

app = FastAPI(title="Semana 9 - DevSecOps", version="1.0.0")

class MessageIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    message: str = Field(min_length=1, max_length=200)

@app.get("/health")
def health():
    return {"status": "ok", "service": "semana9-devsecops"}

@app.get("/", response_class=HTMLResponse)
def home():
    return """<!doctype html><html lang='es'><head><meta charset='utf-8'>
    <meta name='viewport' content='width=device-width,initial-scale=1'>
    <title>Semana 9 | DevSecOps</title><style>
    body{font:16px system-ui;background:#0b1730;color:#eef5ff;margin:0;padding:9vh 8vw}
    section{max-width:750px;background:#152848;border:1px solid #365277;border-radius:18px;padding:34px}
    h1{color:#71d7db}code{color:#fbc673}a{color:#8bf5ca}</style></head>
    <body><section><h1>Laboratorio DevSecOps completo</h1>
    <p>Aplicacion de prueba construida para demostrar SAST, SCA y DAST.</p>
    <p>Healthcheck: <a href='/health'>/health</a></p>
    <p>Documentacion de API: <a href='/docs'>/docs</a></p>
    <p>Las herramientas escanean codigo, dependencias, contenedor y respuestas HTTP.</p>
    </section></body></html>"""

@app.post('/api/messages')
def submit_message(payload: MessageIn):
    return {'received': True, 'name': payload.name, 'length': len(payload.message)}

@app.get('/api/items/{item_id}')
def get_item(item_id: int):
    if item_id < 1 or item_id > 1000:
        raise HTTPException(404, 'Item fuera de rango')
    return {'id': item_id, 'label': f'Producto {item_id}'}
