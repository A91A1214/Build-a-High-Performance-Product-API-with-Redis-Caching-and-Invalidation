import pytest
from fastapi.testclient import TestClient
from src.main import app
import uuid
from unittest.mock import patch, MagicMock

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_product_lifecycle_with_cache():
    with patch("src.services.product_service.cache_service") as mock_cache:
        # Initial state: mock_cache.get returns None (Cache Miss)
        mock_cache.get.return_value = None
        
        # 1. Create a product
        product_data = {
            "name": "Test Product",
            "description": "Integration test product",
            "price": 49.99,
            "stock_quantity": 10
        }
        create_res = client.post("/products/", json=product_data)
        assert create_res.status_code == 201
        product = create_res.json()
        product_id = product["id"]

        # 2. Get product (Cache MISS - first time)
        get_res1 = client.get(f"/products/{product_id}")
        assert get_res1.status_code == 200
        assert get_res1.json()["name"] == "Test Product"
        mock_cache.get.assert_called_with(f"product:{product_id}")
        mock_cache.set.assert_called() # Should cache the product

        # 3. Simulate Cache HIT
        mock_cache.get.return_value = product
        get_res_hit = client.get(f"/products/{product_id}")
        assert get_res_hit.status_code == 200
        assert get_res_hit.json()["id"] == product_id

        # 4. Update product (Invalidates Cache)
        update_data = {"price": 59.99}
        update_res = client.put(f"/products/{product_id}", json=update_data)
        assert update_res.status_code == 200
        assert update_res.json()["price"] == 59.99
        mock_cache.delete.assert_called_with(f"product:{product_id}")

        # 5. Delete product (Invalidates Cache)
        del_res = client.delete(f"/products/{product_id}")
        assert del_res.status_code == 204
        mock_cache.delete.assert_called_with(f"product:{product_id}")

        # 6. Get product (404)
        mock_cache.get.return_value = None
        get_res3 = client.get(f"/products/{product_id}")
        assert get_res3.status_code == 404
