from fastapi.testclient import TestClient
from main import app


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["model_loaded"] is True


def test_predict():
    with TestClient(app) as client:
        response = client.get("/predict", params={"stock_actuel": 100, "ventes_jour": 20})
        assert response.status_code == 200
        data = response.json()
        assert data["stock_actuel"] == 100
        assert data["ventes_jour"] == 20
        assert isinstance(data["jours_de_stock_restants_predits"], (int, float))
        assert data["jours_de_stock_restants_predits"] > 0


def test_predict_missing_params_returns_422():
    with TestClient(app) as client:
        response = client.get("/predict")
        assert response.status_code == 422


def test_predict_invalid_type_returns_422():
    with TestClient(app) as client:
        response = client.get("/predict", params={"stock_actuel": "abc", "ventes_jour": 20})
        assert response.status_code == 422


def test_predict_negative_stock_returns_422():
    with TestClient(app) as client:
        response = client.get("/predict", params={"stock_actuel": -1, "ventes_jour": 20})
        assert response.status_code == 422


def test_predict_zero_or_negative_sales_returns_422():
    with TestClient(app) as client:
        for ventes in (0, -5):
            response = client.get("/predict", params={"stock_actuel": 100, "ventes_jour": ventes})
            assert response.status_code == 422
