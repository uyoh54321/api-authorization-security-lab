from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pwdlib import PasswordHash

from app.auth import create_access_token, get_current_customer

app = FastAPI(title="API Authorization Security Lab")

password_hash = PasswordHash.recommended()

users = {
    "customer1": {
        "customer_id": "CUS-001",
        "password_hash": password_hash.hash("DemoPassword123!")
    },
    "customer2": {
        "customer_id": "CUS-002",
        "password_hash": password_hash.hash("DemoPassword456!")
    }
}

transactions = {
    "TXN-001": {
        "customer_id": "CUS-001",
        "amount": 5000,
        "status": "completed"
    },
    "TXN-002": {
        "customer_id": "CUS-002",
        "amount": 12000,
        "status": "completed"
        
    }
}


@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users.get(form_data.username)

    if not user or not password_hash.verify(
        form_data.password, user["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_access_token(user["customer_id"])

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@app.get("/transactions/{transaction_id}")
def get_transaction(
    transaction_id: str,
    customer_id: str = Depends(get_current_customer)
):
    transaction = transactions.get(transaction_id)

    if not transaction:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    if transaction["customer_id"] != customer_id:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return transaction