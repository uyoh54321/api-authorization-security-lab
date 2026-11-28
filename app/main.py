from fastapi import FastAPI, HTTPException, Header

app = FastAPI(title="API Authorization Security Lab")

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

@app.get("/transactions/{transaction_id}")
async def get_transaction(
    transaction_id: str,
    x_customer_id: str = Header(...)
):
    transaction = transactions.get(transaction_id)

    if transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    if transaction["customer_id"] != x_customer_id:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return transaction