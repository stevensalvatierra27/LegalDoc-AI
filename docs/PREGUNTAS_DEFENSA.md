# Preguntas probables para la sustentación

**1. ¿Por qué eligió un modelo autorregresivo?**  
Porque el problema requiere interpretar instrucciones y texto contractual y generar resúmenes y estructuras en lenguaje natural. Los LLM basados en Transformers son adecuados para generación textual condicionada por contexto.

**2. ¿Qué es RAG en su proyecto?**  
Es la combinación de recuperación de información y generación. Primero se recuperan fragmentos del PDF y luego se entregan al LLM para fundamentar la respuesta. En este MVP la recuperación es léxica TF-IDF, no embeddings densos.

**3. ¿Cómo evita que la IA invente cláusulas?**  
Se instruye al modelo a usar únicamente fragmentos recuperados, declarar datos no identificados y asociar cada hallazgo con un fragmento y página. Esto reduce el riesgo, pero no lo elimina; por eso hay revisión humana.

**4. ¿La IA determina si un contrato es legal?**  
No. El sistema organiza información y señala puntos que podrían requerir revisión. No emite dictámenes ni determina validez o nulidad.

**5. ¿Cómo mide el desempeño?**  
Con documentos anotados manualmente. Se compara la salida con la referencia para calcular exactitud de campos y precision, recall y F1 en detección de cláusulas. También se mide cobertura de evidencia y tiempo.

**6. ¿Qué pasa si el PDF está escaneado?**  
La versión actual requiere texto seleccionable. OCR queda como mejora futura y debe evaluarse por separado.

**7. ¿Cómo aborda privacidad?**  
La demostración utiliza documentos ficticios. Para documentos reales se requerirían finalidad y base jurídica definidas, minimización, anonimización cuando corresponda, controles de acceso, revisión del proveedor de API y cumplimiento de la Ley 29733 y reglamento.

**8. ¿Qué sesgos puede tener?**  
Puede recuperar mejor cláusulas con términos frecuentes o formatos similares a los de prueba. Se compara el recall y la cobertura por tipo de contrato/formato. Esto mide consistencia operativa, no demuestra ausencia de sesgo demográfico.

**9. ¿Qué significa supervisión humana?**  
Una persona revisa el contrato original, verifica las evidencias y decide si acepta, corrige o descarta cada hallazgo antes de cualquier acción.

**10. ¿Cuál es el aporte frente a usar directamente un chatbot?**  
La aplicación integra extracción PDF, segmentación, recuperación de fragmentos, salida estructurada, trazabilidad a páginas, interfaz y protocolo de evaluación para una necesidad empresarial concreta.
