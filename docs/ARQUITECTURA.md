# Arquitectura y justificación técnica

## Familia generativa seleccionada
Modelos autorregresivos basados en Transformers/LLM. Generan texto token a token condicionado por el contexto previo. Esta familia es adecuada porque la tarea requiere comprender instrucciones en lenguaje natural, resumir texto y producir una salida estructurada.

## Por qué no VAE, GAN o difusión
- VAE: útil para aprender representaciones latentes y generar datos similares al entrenamiento, pero no es la opción directa para interpretar contratos y generar resúmenes.
- GAN: se orienta principalmente a generación de datos como imágenes y no es la opción natural para análisis textual contractual.
- Difusión: especialmente útil para generación de imágenes/audio y no resuelve directamente el análisis de cláusulas.
- LLM autorregresivo: se ajusta al contenido textual y a la generación condicionada requerida.

## Recuperación aumentada (RAG)
El sistema segmenta el contrato y recupera fragmentos relacionados con la solicitud mediante TF-IDF y similitud coseno. Los fragmentos recuperados se entregan al LLM como contexto. Esta recuperación léxica es una implementación básica de RAG; no debe confundirse con recuperación vectorial semántica mediante embeddings densos.

## Diagrama
```mermaid
flowchart TD
    A[Usuario carga contrato PDF] --> B[PyMuPDF: extracción por página]
    B --> C[Segmentación en fragmentos]
    C --> D[TF-IDF: vectorización]
    E[Solicitud de análisis] --> F[Recuperación de fragmentos]
    D --> F
    F --> G[Contexto + prompt]
    G --> H[LLM autorregresivo vía API]
    H --> I[JSON estructurado]
    I --> J[Interfaz Streamlit]
    J --> K[Verificación humana con evidencia]
```

## Prompting y control
El prompt exige:
- trabajar solo con los fragmentos suministrados;
- no completar datos ausentes;
- indicar cuando algo no fue identificado;
- no emitir conclusiones jurídicas;
- incluir identificador del fragmento y página;
- devolver una estructura JSON.

## Limitaciones técnicas
La recuperación TF-IDF depende de coincidencias léxicas. El modelo puede omitir datos o generar afirmaciones incorrectas. Los documentos escaneados no se procesan sin OCR. Las citas de fragmento facilitan la verificación, pero no garantizan por sí solas que una interpretación sea correcta.
