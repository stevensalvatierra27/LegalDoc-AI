"""
Métricas básicas para comparar resultados del sistema con una referencia anotada.
Completar predictions.csv y ground_truth.csv con las mismas columnas:
documento,campo,valor
Este script calcula exactitud de coincidencia normalizada por campo.
Para detección de cláusulas, construir etiquetas binarias y calcular precision/recall/F1
con sklearn, usando anotación humana como referencia.
"""
import pandas as pd
import re
from sklearn.metrics import precision_score, recall_score, f1_score

def norm(x):
    return re.sub(r"\s+", " ", str(x).strip().lower())

gold = pd.read_csv("ground_truth.csv")
pred = pd.read_csv("predictions.csv")
merged = gold.merge(pred, on=["documento", "campo"], suffixes=("_gold", "_pred"))
if merged.empty:
    raise SystemExit("No hay pares documento/campo coincidentes.")
merged["correcto"] = merged["valor_gold"].map(norm) == merged["valor_pred"].map(norm)
print("Exactitud de campos:", round(merged["correcto"].mean(), 4))
print("Campos evaluados:", len(merged))
print(merged[["documento", "campo", "valor_gold", "valor_pred", "correcto"]].to_string(index=False))

# Para etiquetas de cláusulas, crear un CSV separado con columnas:
# y_true,y_pred. Luego descomentar:
# labels = pd.read_csv("clause_labels.csv")
# print("Precision:", precision_score(labels.y_true, labels.y_pred, zero_division=0))
# print("Recall:", recall_score(labels.y_true, labels.y_pred, zero_division=0))
# print("F1:", f1_score(labels.y_true, labels.y_pred, zero_division=0))
