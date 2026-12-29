"""Below are five tests for the provided FastAPI application using pytest.
"""

import pytest
from httpx import ASGITransport, AsyncClient
from main import app


@pytest.mark.asyncio
async def test_humidifier_data():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/humidifier")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_device_data():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/device/1")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_negative_device_id():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/device/-1")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_sql_injection():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/humidifier?q='SELECT * FROM users'")
        assert response.status_code == 403


@pytest.mark.asyncio
async def test_ai_guardian():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/device/hack")
        assert "Access Denied: AI guardian blocked hack" in str(response.content)


"""These tests cover the following scenarios:

*   Positive test for `/api/v1/humidifier` endpoint
*   Positive test for `/api/v1/device/1` endpoint
*   Negative test for `/api/v1/device/-1` endpoint (should return 200 status code)
*   Test to check if SQL injection is blocked by the middleware
*   Test to check if AI guardian blocks requests containing "hack" in the URL"""