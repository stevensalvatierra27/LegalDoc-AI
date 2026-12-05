# LegalDoc AI

Prototipo académico de análisis asistido de contratos empresariales mediante un modelo generativo de lenguaje.

## 1. Problema y propósito
El prototipo busca apoyar al personal administrativo/legal de una empresa ficticia, LegalCorp S.A.C., en la lectura de contratos PDF. Extrae texto, recupera fragmentos relevantes y solicita a un LLM que genere un resumen y una estructura de partes, fechas, obligaciones, cláusulas y alertas para revisión humana.

**No es un sistema de asesoría legal.** No determina validez, ilegalidad ni nulidad de cláusulas.

## 2. Arquitectura
1. Interfaz web Streamlit.
2. Extracción de texto por página con PyMuPDF.
3. Segmentación del documento en fragmentos.
4. Recuperación de contexto mediante TF-IDF y similitud coseno (RAG con recuperación léxica).
5. Generación estructurada mediante un LLM autorregresivo accesible por API compatible con OpenAI.
6. Presentación de resultados con referencias a fragmentos/páginas y revisión humana.

## 3. Requisitos
- Python 3.10 o superior.
- Clave de API de un proveedor compatible con el SDK de OpenAI.
- Conexión a internet para llamar al modelo.

## 4. Instalación
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

Copie `.env.example` a `.env` y configure `OPENAI_API_KEY`, `OPENAI_MODEL` y, si corresponde, `OPENAI_BASE_URL`.

## 5. Ejecución
```bash
streamlit run app/main.py
```
Abra la dirección local que muestre Streamlit. Cargue un PDF con texto seleccionable y pulse **Analizar contrato**.

Para probar la interfaz sin API, active **Usar resultado simulado (sin API)**. Este modo solo demuestra la interfaz; no debe presentarse como resultado generado por IA.

## 6. Limitaciones conocidas
- El prototipo trabaja con PDF que contienen texto seleccionable; no incluye OCR para documentos escaneados.
- La recuperación TF-IDF es léxica, no semántica.
- La calidad depende del modelo y de la calidad del PDF.
- Los resultados pueden contener errores o alucinaciones; deben verificarse contra el texto original.
- El análisis se limita a los fragmentos recuperados, no constituye una opinión jurídica completa.

## 7. Evaluación
La carpeta `evaluation/` contiene una plantilla para anotar contratos y un script de métricas. Debe completarse una evaluación real con un conjunto de documentos revisados manualmente. No se deben inventar métricas.

## 8. Privacidad
Use documentos ficticios o anonimizados. No cargue contratos reales con datos personales en servicios externos sin autorización, base jurídica, evaluación de riesgos y controles apropiados. Consulte la Ley peruana N.° 29733 y su reglamento aplicable.

## 9. Estructura
```text
LegalDoc_AI/
├── app/main.py
├── data/samples/
├── docs/
├── evaluation/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```
