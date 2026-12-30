from fastapi import FastAPI, Query
import joblib

app = FastAPI()
model = joblib.load("model.joblib")


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}


@app.get("/predict")
def predict(
    stock_actuel: float = Query(..., ge=0, description="Stock disponible (>= 0)"),
    ventes_jour: float = Query(..., gt=0, description="Ventes moyennes par jour (> 0)"),
):
    pred = float(model.predict([[stock_actuel, ventes_jour]])[0])
    return {
        "stock_actuel": stock_actuel,
        "ventes_jour": ventes_jour,
        "jours_de_stock_restants_predits": round(pred, 2),
    }
