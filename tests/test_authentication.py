import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app

async def login_request(data):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        return await client.post("/token", data=data)

@pytest.mark.asyncio
async def test_successful_login():
    response = await login_request({
        "username": "customer1",
        "password": "DemoPassword123!"
    })

    assert response.status_code == 200
    assert response.json()["access_token"]
    assert response.json()["token_type"] == "bearer"

@pytest.mark.asyncio
async def test_incorrect_password():
    response = await login_request({
        "username": "customer1",
        "password": "WrongPassword"
    })

    assert response.status_code == 401

@pytest.mark.asyncio
async def test_nonexistent_user():
    response = await login_request({
        "username": "unknown_user",
        "password": "WrongPassword"
    })

    assert response.status_code == 401

@pytest.mark.asyncio
async def test_missing_password():
    response = await login_request({
        "username": "customer1"
    })

    assert response.status_code == 422