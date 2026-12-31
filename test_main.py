from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

def test_refund_message():
    response = client.post("/route", json={"message": "Where is my refund?"})
    assert response.json()["route"] == "refunds"
def test_cards_message():
    response = client.post("/route", json={"message": "I lost my card."})
    assert response.json()["route"] == "cards"
def test_cash_message():
    response = client.post("/route", json={"message": "I want to take out cash."})
    assert response.json()["route"] == "cash"
def test_payments_message():
    response = client.post("/route", json={"message": "I want to make a payment."})
    assert response.json()["route"] == "payments"
def test_transfers_message():
    response = client.post("/route", json={"message": "I want to send money."})
    assert response.json()["route"] == "transfers"
def test_account_message():
    response = client.post("/route", json={"message": "I want to update my account details."})
    assert response.json()["route"] == "account"
def test_empty_message_is_rejected():
    response = client.post("/route", json={"message": ""})
    assert response.status_code == 422