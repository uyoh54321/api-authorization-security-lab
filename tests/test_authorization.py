import os
import time
import jwt
import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app

def generate_token(customer_id="CUS-001", expires_in=1800):
    return jwt.encode(
        {
            "sub": customer_id,
            "exp": int(time.time()) + expires_in
        },
        os.environ["JWT_SECRET_KEY"],
        algorithm="HS256"
    )

async def request_transaction(transaction_id, token=None):
    headers = {}

    if token is not None:
        headers["Authorization"] = f"Bearer {token}"

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        return await client.get(
            f"/transactions/{transaction_id}",
            headers=headers
        )

@pytest.mark.asyncio
async def test_authorized_access():
    token = generate_token()
    response = await request_transaction("TXN-001", token)

    assert response.status_code == 200
    assert response.json() == {
        "customer_id": "CUS-001",
        "amount": 5000,
        "status": "completed"
    }

@pytest.mark.asyncio
async def test_unauthorized_access():
    token = generate_token()
    response = await request_transaction("TXN-002", token)

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Transaction not found"
    }

@pytest.mark.asyncio
async def test_nonexistent_transaction():
    token = generate_token()
    response = await request_transaction("TXN-999", token)

    assert response.status_code == 404

@pytest.mark.asyncio
async def test_missing_token():
    response = await request_transaction("TXN-001")

    assert response.status_code == 401

@pytest.mark.asyncio
async def test_invalid_token():
    response = await request_transaction(
        "TXN-001", "invalid-token"
    )

    assert response.status_code == 401

@pytest.mark.asyncio
async def test_expired_token():
    token = generate_token(expires_in=-60)
    response = await request_transaction("TXN-001", token)

    assert response.status_code == 401

@pytest.mark.asyncio
async def test_tampered_token():
    token = generate_token()
    tampered_token = token.rsplit(".", 1)[0] + ".invalidsignature"

    response = await request_transaction(
        "TXN-001", tampered_token
    )

    assert response.status_code == 401