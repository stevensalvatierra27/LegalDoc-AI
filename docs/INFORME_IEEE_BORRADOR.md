# LegalDoc AI: Sistema inteligente para el análisis automatizado de contratos empresariales mediante modelos generativos de inteligencia artificial

**Autor:** Bryan Steven Salvatierra Quesada  
**Afiliación:** Universidad Privada Antenor Orrego, Escuela de Ingeniería de Sistemas e Inteligencia Artificial, Trujillo, Perú.

## Resumen
La revisión de contratos empresariales requiere localizar y comprender información distribuida en documentos extensos, como las partes involucradas, fechas, obligaciones y cláusulas relevantes. Este trabajo propone LegalDoc AI, un prototipo web orientado a apoyar el análisis documental en el contexto de una empresa ficticia denominada LegalCorp S.A.C. La solución integra extracción de texto desde archivos PDF, segmentación documental, recuperación léxica de fragmentos mediante TF-IDF y similitud coseno, y un modelo generativo autorregresivo accesible mediante API. El modelo recibe los fragmentos recuperados y genera un resumen y una estructura de datos con referencias a la página y al fragmento de origen. La interfaz permite revisar la evidencia y descargar el resultado en formato JSON. La propuesta incorpora supervisión humana y advierte que el sistema no sustituye el criterio profesional ni determina la validez jurídica de las cláusulas. La evaluación se plantea mediante un conjunto de contratos de prueba anotados manualmente, utilizando exactitud de campos, precisión, recobrado, F1, cobertura de evidencia y tiempo de procesamiento. Los resultados cuantitativos deberán completarse después de ejecutar las pruebas reales; por tanto, este borrador no atribuye métricas no verificadas al prototipo.

**Palabras clave:** inteligencia artificial generativa, modelos autorregresivos, Transformers, análisis contractual, RAG, procesamiento de documentos.

## I. INTRODUCCIÓN
Las organizaciones que administran contratos deben revisar documentos para identificar condiciones, responsabilidades, plazos y obligaciones. Cuando esta actividad se realiza manualmente, el personal debe recorrer el texto y localizar información que puede encontrarse en distintas secciones. Este trabajo plantea un caso de estudio para LegalCorp S.A.C., empresa ficticia que gestiona contratos con clientes y proveedores.

El objetivo es desarrollar un prototipo que apoye la revisión documental mediante un modelo generativo de lenguaje. La contribución consiste en integrar recuperación de fragmentos, generación estructurada y referencias al documento fuente, manteniendo la validación final bajo responsabilidad humana.

## II. MARCO TEÓRICO Y TRABAJOS RELACIONADOS
Los modelos generativos aprenden patrones de los datos para producir contenido nuevo. Entre las familias revisadas en el curso se encuentran VAE, GAN, modelos autorregresivos y modelos de difusión. Para el análisis de contratos se selecciona la familia autorregresiva basada en Transformers, debido a su capacidad para procesar instrucciones y generar texto condicionado por un contexto.

La generación aumentada por recuperación (RAG) combina recuperación de información con generación: primero se localizan fragmentos relevantes y luego se proporciona ese contexto al modelo. En este prototipo se usa recuperación léxica TF-IDF, por lo que no se afirma que se utilicen embeddings densos ni búsqueda semántica vectorial.

## III. METODOLOGÍA E IMPLEMENTACIÓN
El caso empresarial es ficticio. Los documentos de demostración son sintéticos y no representan contratos reales. El flujo comprende: carga de PDF, extracción con PyMuPDF, segmentación, recuperación de fragmentos mediante TF-IDF, envío del contexto a un LLM autorregresivo mediante API y visualización del resultado en Streamlit.

La salida se organiza en tipo de documento, resumen, partes, fechas, obligaciones, cláusulas, alertas y limitaciones. El prompt restringe al modelo a los fragmentos suministrados, exige evidencia por identificador y prohíbe emitir conclusiones jurídicas definitivas.

## IV. RESULTADOS Y EVALUACIÓN
**Completar después de ejecutar la aplicación y el protocolo de evaluación.** No incluir cifras estimadas ni resultados simulados como evidencia real.

Se propone anotar manualmente un conjunto de contratos de prueba y comparar los campos generados con una referencia humana. Para extracción de campos se calculará exactitud; para detección de cláusulas, precisión, recobrado y F1; para trazabilidad, porcentaje de hallazgos con evidencia verificable; y para eficiencia, tiempo desde carga hasta resultado.

Tabla de resultados pendiente:
| Métrica | Resultado |
|---|---|
| Exactitud de campos | Pendiente de medición |
| Precisión de cláusulas | Pendiente de medición |
| Recobrado de cláusulas | Pendiente de medición |
| F1 | Pendiente de medición |
| Hallazgos con evidencia | Pendiente de medición |
| Tiempo medio de procesamiento | Pendiente de medición |

## V. IMPACTO ÉTICO Y CUMPLIMIENTO NORMATIVO
La solución puede procesar datos personales contenidos en contratos. Para la demostración se deben utilizar documentos ficticios o anonimizados. Antes de un despliegue real se requiere definir responsable del tratamiento, finalidad, base jurídica, información al titular, retención, seguridad y condiciones de transferencia a proveedores externos, conforme a la Ley N.° 29733 y su reglamento aplicable.

En sesgos, se medirá el desempeño por tipo de contrato y se revisará si la recuperación o extracción favorece ciertos formatos. Esta comparación es una evaluación de consistencia operativa y no equivale a demostrar ausencia de sesgo demográfico. En transparencia, se informa el uso de IA y se muestran fragmentos de evidencia. La supervisión humana es obligatoria: ninguna alerta debe convertirse automáticamente en decisión jurídica.

La Matriz EICE complementa esta sección con riesgos, probabilidad, impacto, mitigaciones y evidencias.

## VI. CONCLUSIONES Y TRABAJO FUTURO
LegalDoc AI propone una forma de apoyar la revisión de contratos mediante recuperación de fragmentos y generación estructurada. Su valor reside en organizar información y facilitar la localización de evidencia, no en reemplazar el análisis profesional. Como trabajo futuro se plantea incorporar OCR, embeddings multilingües, evaluación con más contratos, control de acceso, auditoría y almacenamiento seguro.

## REFERENCIAS
Completar con fuentes primarias verificadas y numeradas según IEEE. Se recomienda incluir el artículo original de Transformers, documentación oficial de PyMuPDF, Streamlit, scikit-learn, documentación del proveedor LLM, Ley N.° 29733, reglamento vigente, Recomendación UNESCO sobre Ética de IA (2021) e IEEE Ethically Aligned Design. Verificar edición, año, URL y fecha de consulta antes de entregar.
