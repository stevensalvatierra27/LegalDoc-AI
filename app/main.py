import os, json, re
from typing import List, Dict, Any
import streamlit as st
import fitz
from dotenv import load_dotenv
from openai import OpenAI
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()
st.set_page_config(page_title="LegalDoc AI", page_icon="⚖️", layout="wide")

st.title("⚖️ LegalDoc AI")
st.caption("Asistente de análisis documental para contratos empresariales | Prototipo académico")

st.warning(
    "Aviso: este sistema utiliza inteligencia artificial para apoyar la revisión documental. "
    "No brinda asesoría legal, no determina la validez de un contrato y no sustituye la revisión "
    "de un profesional. Verifique siempre los resultados con el documento original."
)

def extract_pdf(uploaded_file):
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    pages = []
    for idx, page in enumerate(doc):
        text = page.get_text("text").strip()
        if text:
            pages.append({"page": idx + 1, "text": text})
    return pages

def make_chunks(pages, chunk_size=1300, overlap=180):
    chunks = []
    for p in pages:
        text = re.sub(r"\s+", " ", p["text"]).strip()
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            piece = text[start:end].strip()
            if piece:
                chunks.append({"id": f"P{p['page']}-C{len(chunks)+1}", "page": p["page"], "text": piece})
            if end == len(text):
                break
            start = max(0, end - overlap)
    return chunks

def retrieve_chunks(question, chunks, top_k=6):
    if not chunks:
        return []
    corpus = [c["text"] for c in chunks]
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), strip_accents="unicode", lowercase=True)
    matrix = vectorizer.fit_transform(corpus + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
    indices = scores.argsort()[::-1][:min(top_k, len(chunks))]
    return [{**chunks[i], "score": float(scores[i])} for i in indices]

def get_client():
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        return None
    base_url = os.getenv("OPENAI_BASE_URL", "").strip() or None
    return OpenAI(api_key=key, base_url=base_url)

def parse_json(text):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.S)
        if match:
            return json.loads(match.group(0))
        raise

def analyze_contract(question, retrieved, model):
    client = get_client()
    if client is None:
        raise RuntimeError("No se encontró OPENAI_API_KEY. Configure el archivo .env o use el modo demostración.")
    context = "\n\n".join(
        f"[{c['id']} | página {c['page']}]\n{c['text']}" for c in retrieved
    )
    system_prompt = """
Eres un asistente de análisis documental para contratos empresariales en español.
Trabajas exclusivamente con el texto proporcionado. No inventes datos ni completes vacíos.
Si un dato no aparece, escribe "No identificado en los fragmentos revisados".
No declares que una cláusula es ilegal, nula o abusiva. Puedes señalarla como punto que
requiere revisión profesional y explicar por qué, sin emitir una conclusión jurídica.
Cada hallazgo debe incluir evidencia con el identificador del fragmento y página.
Devuelve exclusivamente un objeto JSON válido con esta estructura:
{
 "tipo_documento": "...",
 "resumen_ejecutivo": "...",
 "partes": [{"rol":"...","nombre":"...","evidencia":"P1-C1"}],
 "fechas_relevantes": [{"evento":"...","fecha":"...","evidencia":"..."}],
 "obligaciones": [{"responsable":"...","obligacion":"...","plazo":"...","evidencia":"..."}],
 "clausulas_relevantes": [{"clausula":"...","descripcion":"...","observacion":"...","evidencia":"..."}],
 "posibles_alertas": [{"alerta":"...","motivo":"...","prioridad":"Baja/Media/Alta","evidencia":"..."}],
 "datos_no_identificados": ["..."],
 "limitaciones": ["..."]
}
"""
    user_prompt = f"""
Pregunta o enfoque solicitado: {question}

Fragmentos recuperados del contrato:
{context}

Analiza solo estos fragmentos. Cuando sea necesario indicar una ausencia, aclara que
solo se revisaron los fragmentos recuperados y no afirmes que el documento completo carece
de esa información.
"""
    response = client.chat.completions.create(
        model=model,
        temperature=0.1,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    return parse_json(response.choices[0].message.content)

def demo_result():
    return {
        "tipo_documento": "Contrato de prestación de servicios (resultado de demostración)",
        "resumen_ejecutivo": "El documento de ejemplo establece una relación de prestación de servicios entre una empresa contratante y un proveedor. Se describen el objeto, el plazo, la contraprestación y obligaciones generales. Este resultado es simulado y no proviene de un modelo generativo.",
        "partes": [
            {"rol": "Contratante", "nombre": "Comercial Andina S.A.C.", "evidencia": "P1-C1"},
            {"rol": "Proveedor", "nombre": "Servicios Integrales del Norte S.A.C.", "evidencia": "P1-C1"}
        ],
        "fechas_relevantes": [
            {"evento": "Inicio del contrato", "fecha": "02/01/2026", "evidencia": "P1-C1"},
            {"evento": "Fin del contrato", "fecha": "31/12/2026", "evidencia": "P1-C1"}
        ],
        "obligaciones": [
            {"responsable": "Proveedor", "obligacion": "Prestar el servicio descrito en el contrato", "plazo": "Durante la vigencia contractual", "evidencia": "P1-C1"},
            {"responsable": "Contratante", "obligacion": "Realizar el pago acordado", "plazo": "Según cronograma pactado", "evidencia": "P1-C1"}
        ],
        "clausulas_relevantes": [
            {"clausula": "Objeto", "descripcion": "Define el servicio contratado", "observacion": "Verificar que el alcance esté descrito con suficiente precisión", "evidencia": "P1-C1"},
            {"clausula": "Penalidad", "descripcion": "Contempla consecuencias ante incumplimiento", "observacion": "Revisar proporcionalidad y condiciones de aplicación con asesoría legal", "evidencia": "P1-C1"}
        ],
        "posibles_alertas": [
            {"alerta": "Verificar condiciones de terminación anticipada", "motivo": "Confirmar si se especifican causas, aviso previo y efectos", "prioridad": "Media", "evidencia": "P1-C1"}
        ],
        "datos_no_identificados": ["No se evalúa la validez jurídica del contrato."],
        "limitaciones": ["Modo demostración: información ilustrativa; no constituye una inferencia real del modelo."]
    }

with st.sidebar:
    st.header("Configuración")
    model = st.text_input("Modelo del proveedor", value=os.getenv("OPENAI_MODEL", "gpt-4o-mini"))
    top_k = st.slider("Fragmentos de contexto", 2, 10, 6)
    demo_mode = st.checkbox("Usar resultado simulado (sin API)", value=False)
    st.markdown("---")
    st.caption("La API se configura mediante OPENAI_API_KEY y, opcionalmente, OPENAI_BASE_URL.")

uploaded = st.file_uploader("Cargar contrato en PDF", type=["pdf"])
question = st.text_area(
    "Enfoque del análisis",
    value="Analiza el contrato e identifica partes, fechas, obligaciones, cláusulas relevantes y posibles puntos que requieren revisión.",
    height=100
)

if uploaded:
    try:
        pages = extract_pdf(uploaded)
        if not pages:
            st.error("No se pudo extraer texto. El PDF podría ser una imagen escaneada. Este prototipo requiere PDF con texto seleccionable.")
        else:
            chunks = make_chunks(pages)
            c1, c2, c3 = st.columns(3)
            c1.metric("Páginas con texto", len(pages))
            c2.metric("Fragmentos creados", len(chunks))
            c3.metric("Caracteres extraídos", sum(len(p["text"]) for p in pages))
            with st.expander("Vista previa del texto extraído"):
                st.text("\n\n".join(f"Página {p['page']}\n{p['text'][:1200]}" for p in pages[:3]))
            if st.button("Analizar contrato", type="primary", use_container_width=True):
                with st.spinner("Procesando documento..."):
                    retrieved = retrieve_chunks(question, chunks, top_k=top_k)
                    try:
                        if demo_mode:
                            result = demo_result()
                            simulated = True
                        else:
                            result = analyze_contract(question, retrieved, model)
                            simulated = False
                        st.session_state["analysis_result"] = result
                        st.session_state["analysis_sources"] = retrieved
                        st.session_state["analysis_simulated"] = simulated
                    except Exception as e:
                        st.error(f"No se pudo completar el análisis: {e}")
            if "analysis_result" in st.session_state:
                result = st.session_state["analysis_result"]
                if st.session_state.get("analysis_simulated"):
                    st.info("Resultado simulado para probar la interfaz. No representa una respuesta real del modelo.")
                else:
                    st.success("Análisis generado. Revise cada evidencia en el documento original.")
                st.subheader("Resumen ejecutivo")
                st.write(result.get("resumen_ejecutivo", ""))
                a, b = st.columns(2)
                with a:
                    st.markdown("#### Tipo de documento")
                    st.write(result.get("tipo_documento", "No identificado"))
                    st.markdown("#### Partes")
                    st.json(result.get("partes", []))
                    st.markdown("#### Fechas relevantes")
                    st.json(result.get("fechas_relevantes", []))
                with b:
                    st.markdown("#### Obligaciones")
                    st.json(result.get("obligaciones", []))
                    st.markdown("#### Cláusulas relevantes")
                    st.json(result.get("clausulas_relevantes", []))
                st.markdown("#### Posibles alertas para revisión humana")
                st.json(result.get("posibles_alertas", []))
                st.markdown("#### Datos no identificados y limitaciones")
                st.json({
                    "datos_no_identificados": result.get("datos_no_identificados", []),
                    "limitaciones": result.get("limitaciones", [])
                })
                st.markdown("#### Fragmentos recuperados como evidencia")
                for item in st.session_state.get("analysis_sources", []):
                    with st.expander(f"{item['id']} · Página {item['page']} · Relevancia {item['score']:.3f}"):
                        st.write(item["text"])
                st.download_button(
                    "Descargar análisis JSON",
                    data=json.dumps(result, ensure_ascii=False, indent=2),
                    file_name="analisis_legaldoc.json",
                    mime="application/json"
                )
    except Exception as e:
        st.error(f"Error al leer el PDF: {e}")
else:
    st.info("Cargue un PDF para comenzar. Use los contratos ficticios incluidos en data/samples para la demostración.")

st.markdown("---")
st.caption("LegalDoc AI · Prototipo académico · La revisión y decisión final corresponden a una persona responsable.")
