# 13. Apártalo crece
> Evidencia 2 · Ejercicio 5 · Tema 10 · 🎩 Scrum Master (SM) de toda la empresa

**Proyecto:** Apártalo — Barbería Filo (variante 1)  
**Fecha de análisis:** 30 de noviembre de 2026  
**Tipo de propuesta:** diseño organizacional para el escenario hipotético de crecimiento a 34 personas; no se afirma que esta estructura ya haya sido implementada.

## 13.1 La estructura

**Elección:** combinación de la **Figura 1** (varios equipos colaborando en componentes comunes) y la **Figura 2** (varios backlogs coordinados por un *Product Manager*).

La empresa posee ocho aplicaciones para clientes y un núcleo reutilizable de **reservas, pagos y cancelaciones**. Propongo **cuatro equipos de entrega de siete personas**, **cuatro backlogs coordinados** (uno por equipo) y dos responsables de producto. Tres equipos atienden aplicaciones cliente; el cuarto es responsable del núcleo común. Así, el código del núcleo tiene propietarios claros, pero los cambios de cada cliente se priorizan en su backlog correspondiente.

![Organigrama propuesto de Apártalo, con cuatro equipos y especialistas compartidos](img/estructura_apartalo.png)

| Equipo | Integrantes (devs, testers, otros) | Backlog | PO responsable | Qué construye |
|---|---|---|---|---|
| **A — Barbería Filo** | 5 desarrolladores + 2 testers = **7** | **A — Clientes 1 y 2** | PO de aplicaciones cliente | Variante **Barbería Filo** y otra aplicación; interfaz y reglas específicas |
| **B — Clientes** | 5 desarrolladores + 2 testers = **7** | **B — Clientes 3 a 5** | PO de aplicaciones cliente | Tres aplicaciones y sus necesidades particulares |
| **C — Clientes** | 6 desarrolladores + 1 tester = **7** | **C — Clientes 6 a 8** | PO de aplicaciones cliente | Tres aplicaciones y sus necesidades particulares |
| **D — Núcleo común** | 6 desarrolladores + 1 tester = **7** | **D — Núcleo** | Product Manager, también PO técnico del núcleo | API y reglas compartidas de reservas, pagos y cancelaciones |
| **Especialistas transversales** | 2 DBA + 2 diseñadores = **4** | Solicitudes priorizadas desde A–D | Coordinación de ambos responsables de producto | Modelo de datos, migraciones, UX y diseño transversal |
| **Dirección de producto** | 1 Product Manager + 1 PO = **2** | Coordinan cuatro backlogs | PM y PO de clientes | Estrategia, prioridades y dependencias |
| **TOTAL** | **22 desarrolladores + 6 testers + 2 DBA + 2 diseñadores + 2 de producto = 34** | **4 backlogs** | **2 responsables de producto** | Ocho aplicaciones y núcleo común |

**¿Hay Product Manager?** Sí. Una de las dos personas de producto desempeña ese rol y también es PO del núcleo D; la otra es PO de los tres backlogs de aplicaciones A, B y C. Es una solución austera para una startup, pero **el PO de clientes puede saturarse**: se limita el WIP, se celebran refinamientos por equipo y se nombran representantes técnicos por aplicación para preparar decisiones. Esos representantes **no sustituyen** al PO al aceptar historias.

**¿Cómo lograr que cada cliente sienta que tiene equipo propio?** Aunque no es posible ofrecer ocho equipos completos e independientes con 34 personas, cada app tendrá una pareja de contactos técnicos estables dentro de su equipo, su vista de prioridades, demostraciones diferenciadas y criterios de aceptación propios. Los equipos comparten personas de forma explícita, sin prometer dedicación exclusiva inexistente.

## 13.2 Los tamaños, justificados

- **Regla 1 de Deloitte: si un equipo supera 10 personas, se divide.** Cada equipo propuesto tiene 7 integrantes operativos. Ninguno rebasa 10. Los DBA, diseñadores y responsables de producto son **compartidos** y no se contabilizan de nuevo en cada equipo.
- **Regla 2 de Deloitte: dos testers por cada 4 o 5 desarrolladores.** A y B tienen 5 desarrolladores y 2 testers, por lo que cumplen exactamente esa proporción. C y D tienen 6 desarrolladores y solo 1 tester: **no cumplen** la recomendación. Esto se reconoce como un riesgo real de capacidad, no como una regla satisfecha. Con 22 desarrolladores, la proporción orientativa exigiría alrededor de **9 a 11 testers**; hay 6, por lo que faltarían aproximadamente **3 a 5** para esa proporción global. Mientras se consigue esa capacidad, los testers de A y B apoyarán pruebas de integración críticas; todos los equipos automatizarán pruebas y se priorizará la contratación o redistribución de QA.
- **Otra cifra del Tema 10:** Davis (2013) propone **7 ± 2 personas** (5–9). Nuestros cuatro equipos tienen 7, dentro del intervalo. Con la fórmula de Brooks, `n(n−1)/2`, siete personas implican `7×6/2 = 21` posibles canales internos de comunicación; diez personas implicarían `10×9/2 = 45`. Mantener grupos pequeños simplifica la coordinación, aunque añade dependencias entre equipos que se gestionan con Scrum de scrums.
- **Los 2 DBA y 2 diseñadores:** trabajan como capacidad transversal compartida, con una cola de solicitudes priorizada. Los DBA revisan cambios de esquema, rendimiento y migraciones del núcleo; los diseñadores mantienen patrones de interfaz y accesibilidad entre aplicaciones. Cada solicitud tiene un responsable y fechas de revisión para reducir cuellos de botella.

La distribución permite especialización sin duplicar profesionales escasos, pero **no garantiza cobertura completa de QA ni disponibilidad inmediata de los especialistas**.

## 13.3 Scrum de scrums

- **Quién va:** un representante técnico de cada uno de los cuatro equipos; participan el Scrum Master facilitador y, cuando hay decisiones de producto, el PO o Product Manager correspondiente. No es una reunión de los 34 integrantes.
- **Cada cuánto:** **dos veces por semana**, durante 15–20 minutos, por videollamada para incluir Guadalajara. Se convoca una sesión extraordinaria si un cambio del núcleo bloquea varios equipos.
- **Qué se coordina:** dependencias entre backlogs, versiones y contratos de API, compatibilidad, calendarios de integración, migraciones de base de datos, pruebas cruzadas y bloqueos que un solo equipo no puede resolver.
- **Ejemplo con el cambio de Don Rogelio:** Barbería Filo solicita cambiar de **50 % a 30 %** el cargo por cancelación con anticipación de al menos dos y menos de 24 horas. Si el cálculo vive en el núcleo común, modificarlo globalmente podría cambiar la política de las otras siete aplicaciones. En Scrum de scrums, A propone la necesidad, D explica el contrato de la API y B/C validan el impacto. El acuerdo técnico es parametrizar una **política por cliente**, proteger con pruebas los límites de 2 y 24 horas, coordinar su despliegue y evitar exponer información identificable de pacientes en Issues o tableros. El **PO/PM** confirma la prioridad y qué historias entran en cada backlog. Así se atiende la petición de Barbería Filo sin imponerla a otras apps.

## 13.4 La colaboración, con mis datos

La relación **PO–equipo** se mide mediante `velocidad actual / velocidad esperada`. Para el proyecto individual se usan los puntos comprometidos como referencia de velocidad esperada y los puntos de historias completas como velocidad actual. **La aceptación final del PO para el Sprint 2 aún debe comprobarse en la revisión**, por lo que sus cifras se presentan como *escenario de cierre condicionado*, no como resultado de una aprobación que no hemos documentado.

| Medición | Operación | Resultado |
|---|---|---|
| Velocidad del periodo, **Sprint 1**, verificada | `11 / 14 × 100` | **78.57 %** |
| Velocidad del periodo, **Sprint 2**, provisional | `(3 H16 + 5 H09 + 5 H10) / 16 × 100 = 13 / 16 × 100` | **81.25 %**, sujeto a aceptación del PO |
| Velocidad del **periodo completo**, provisional | `(11 + 13) / (14 + 16) × 100 = 24 / 30 × 100` | **80 %**, sujeto a aceptación del PO |
| **PO–cliente** (0 a 10) | Valoración **simulada** desde la perspectiva de Don Rogelio | **8/10** |
| **Equipo–cliente** (1 a 10) | Valoración **simulada** desde la perspectiva de Don Rogelio | **7/10** |

**Qué se entregó y qué queda pendiente:** las **83 pruebas** de R1, R2, R3 y RNF terminaron en verde. H16, H09 y H10 poseen evidencia técnica de sus reglas (13 SP en conjunto); sin embargo, **H06 continúa incompleta** porque calcular el 100 % de inasistencia no demuestra que la cita quede *registrada como inasistencia*. Por ello no se incluyen sus 3 SP como entregados. La aceptación formal y los estados finales del Project deben revisarse antes de publicar una velocidad real definitiva.

**Justificación de las calificaciones simuladas:**

- **PO–cliente, 8/10:** el PO atendió el cambio de Don Rogelio, actualizó los criterios comprobables y mantuvo la regla nueva con pruebas de regresión. Se descuentan puntos por la falta de una revisión final documentada directamente con el cliente y el seguimiento tardío del sprint.
- **Equipo–cliente, 7/10:** el equipo entregó pruebas sólidas y no rompió R1/R2 al incorporar R3, pero H06 no completó todos los criterios. Además, todavía falta demostrar la revisión de las historias aceptadas ante el cliente; no se atribuyen comentarios reales que no constan.

**La relación más débil y qué cambiaría primero:** **equipo–cliente (7/10)**. Frente a ella, el indicador provisional PO–equipo equivale a 8.125 sobre 10, aunque mide productividad y no satisfacción, por lo que no son escalas idénticas. La primera mejora sería programar una **revisión con demostración** de todas las historias y sus criterios con Don Rogelio, resolver el registro de inasistencias de H06 y dejar por escrito su aceptación o rechazo. A continuación, registrar avances y bloqueos en el tablero durante el sprint, no al cierre.

## 13.5 Las estrategias

Se seleccionan cuatro nombres **exactos del Tema 10** de las 16 características de los equipos disciplinados de Ambler y Lines:

| Característica | ¿La protege mi diseño? | Cómo |
|---|---|---|
| **Son pequeños** | **Sí** | Cuatro equipos de siete integrantes, dentro de 7 ± 2 y bajo el límite de 10; las dependencias cruzadas van a Scrum de scrums. |
| **Enfocados** | **Sí** | Los equipos A, B y C mantienen sus metas por aplicaciones cliente; D tiene una responsabilidad clara sobre el núcleo compartido. Cada backlog prioriza un objetivo. |
| **Siguen una estrategia común** | **Sí** | Comparten DoD, pruebas automatizadas, contrato de API, criterios de seguridad y calendario de integración definidos en Scrum de scrums. |
| **Cuentan con recursos adecuados** | **No del todo** | Solo hay seis testers para 22 desarrolladores, por debajo de la segunda regla de Deloitte, y cuatro especialistas compartidos pueden saturarse. **Mitigación:** automatizar regresiones, reservar capacidad de QA para integraciones, limitar WIP, priorizar las solicitudes de DBA/diseño y contratar más testers si el volumen lo justifica. |

**Conclusión:** la combinación de cuatro backlogs, cuatro equipos pequeños y coordinación corporativa protege la identidad de cada cliente y reduce el riesgo de cambios incompatibles en el núcleo. La principal debilidad es la capacidad de pruebas y especialistas; debe gestionarse explícitamente, no ocultarse.
