import pytest
from httpx import ASGITransport, AsyncClient
from main import app

@pytest.mark.asyncio
async def test_api_legitimate_request():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/humidifier?q=normal")
        assert response.status_code == 200

@pytest.mark.asyncio
async def test_api_waf_blocks_attack():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/humidifier?q=select or 1=1--")
        assert response.status_code == 403
