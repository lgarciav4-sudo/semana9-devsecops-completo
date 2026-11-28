from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health():
    assert client.get('/health').json()['status'] == 'ok'

def test_valid_message():
    res=client.post('/api/messages',json={'name':'Ana','message':'hola'})
    assert res.status_code==200
    assert res.json()['length']==4

def test_invalid_input():
    assert client.post('/api/messages',json={'name':'','message':''}).status_code==422

def test_invalid_item():
    assert client.get('/api/items/-1').status_code==404
