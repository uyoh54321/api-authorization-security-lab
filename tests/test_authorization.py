import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_authorized_access():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        response = await client.get(
            "/transactions/TXN-001",
            headers={"X-Customer-ID": "CUS-001"}
        )

    assert response.status_code == 200
    assert response.json() == {
        "customer_id": "CUS-001",
        "amount": 5000,
        "status": "completed"
    }

@pytest.mark.asyncio
async def test_unauthorized_access():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        response = await client.get(
            "/transactions/TXN-002",
            headers={"X-Customer-ID": "CUS-001"}
        )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Transaction not found"
    }

@pytest.mark.asyncio
async def test_nonexistent_transaction():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        response = await client.get(
            "/transactions/TXN-999",
            headers={"X-Customer-ID": "CUS-001"}
        )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Transaction not found"
    }