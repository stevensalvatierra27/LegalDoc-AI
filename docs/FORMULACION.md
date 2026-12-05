# LegalDoc AI – Formulación del proyecto

## Título
**LegalDoc AI: Sistema inteligente para el análisis automatizado de contratos empresariales mediante modelos generativos de inteligencia artificial.**

## Contexto empresarial
LegalCorp S.A.C. es una empresa ficticia que brinda servicios empresariales y mantiene relaciones comerciales con clientes y proveedores. En sus operaciones administra contratos de prestación de servicios y acuerdos comerciales.

## Problema
La revisión manual de contratos puede demandar tiempo y dificultar la localización de fechas, obligaciones, condiciones, penalidades y cláusulas que requieren atención. La información contractual suele encontrarse distribuida en documentos extensos y con formatos distintos. En este caso de estudio se plantea la necesidad de apoyar la revisión documental sin transferir a la IA la decisión legal.

## Pregunta del proyecto
¿Cómo puede un sistema basado en modelos generativos de IA apoyar el análisis y la extracción estructurada de información relevante de contratos empresariales en LegalCorp S.A.C.?

## Objetivo general
Desarrollar un sistema web basado en un modelo generativo de lenguaje para apoyar el análisis y procesamiento de contratos empresariales en formato PDF de LegalCorp S.A.C.

## Objetivos específicos
1. Extraer y segmentar el contenido textual de contratos empresariales en PDF.
2. Implementar un mecanismo de recuperación de fragmentos relevantes y su análisis mediante un modelo generativo de lenguaje.
3. Desarrollar una interfaz web que presente resúmenes, partes, fechas, obligaciones, cláusulas y posibles alertas con referencias al documento.
4. Evaluar la calidad de extracción y generación mediante comparación con anotaciones manuales de un conjunto de prueba.

## Justificación
La propuesta atiende una tarea administrativa concreta: localizar y organizar información contractual. El modelo generativo permite resumir y estructurar texto; la recuperación de fragmentos aporta contexto documental y evidencia. La supervisión humana reduce el riesgo de utilizar una respuesta incorrecta como decisión legal.

## Alcance funcional
- Carga de un archivo PDF por sesión.
- Extracción de texto de PDF con texto seleccionable.
- Segmentación del contenido.
- Recuperación TF-IDF de fragmentos relevantes.
- Generación de un resumen y datos estructurados.
- Visualización de evidencia por identificador de fragmento y página.
- Descarga de resultados JSON.
- Modo simulado para probar la interfaz sin API, claramente identificado.

## Fuera del alcance
- Asesoría jurídica o determinación de validez contractual.
- Firma digital, negociación o modificación automática de contratos.
- OCR de PDF escaneados.
- Integración con sistemas empresariales reales.
- Almacenamiento permanente de contratos.
- Decisiones automáticas de aprobación, rechazo o sanción.

## Usuarios
Personal administrativo y profesionales legales que revisan contratos y validan los resultados del sistema.

## Requerimientos funcionales
RF01. El sistema permitirá cargar un documento PDF.
RF02. El sistema extraerá el texto por página.
RF03. El sistema segmentará el texto en fragmentos.
RF04. El sistema recuperará fragmentos relacionados con la solicitud de análisis.
RF05. El sistema enviará el contexto recuperado al modelo generativo.
RF06. El sistema generará un resumen ejecutivo.
RF07. El sistema identificará partes, fechas, obligaciones, cláusulas y alertas.
RF08. Cada hallazgo deberá incluir referencia a fragmento/página cuando exista evidencia.
RF09. El sistema permitirá visualizar los fragmentos recuperados.
RF10. El sistema permitirá descargar el resultado en JSON.
RF11. El sistema mostrará un aviso de uso de IA y sus limitaciones.

## Requerimientos no funcionales
RNF01. Usabilidad: interfaz simple y comprensible.
RNF02. Rendimiento: procesar documentos de prueba de tamaño moderado en un tiempo medible.
RNF03. Confiabilidad: mostrar errores de extracción/API sin ocultarlos.
RNF04. Transparencia: distinguir resultados reales de resultados simulados.
RNF05. Privacidad: utilizar documentos ficticios/anonimizados y no almacenar contratos de forma permanente.
RNF06. Mantenibilidad: separar dependencias, código, configuración y documentación.

## Hipótesis de trabajo
La integración de recuperación de fragmentos y un modelo generativo de lenguaje permitirá producir resúmenes y campos contractuales estructurados que faciliten la revisión humana, manteniendo trazabilidad hacia el documento fuente.

## Variables y evaluación
- Variable de entrada/solución: sistema de análisis contractual basado en recuperación documental y modelo generativo.
- Resultados observables: exactitud de campos extraídos, precisión/recobrado/F1 para identificación de cláusulas, cobertura de evidencia y tiempo de procesamiento.
No se afirma mejora cuantitativa hasta ejecutar las pruebas.
