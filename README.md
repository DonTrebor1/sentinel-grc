# SENTINEL-GRC
```
███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗      ██████╗ ██████╗  ██████╗
██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║     ██╔════╝ ██╔══██╗██╔════╝
███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║     ██║  ███╗██████╔╝██║
╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║     ██║   ██║██╔══██╗██║
███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗╚██████╔╝██║  ██║╚██████╗
╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝ ╚═════╝
```

**GRC Maturity Assessment Tool · ISO 27001:2022 · ISO 42001:2023 · ISO 22301:2019**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![ISO 27001](https://img.shields.io/badge/ISO-27001%3A2022-blue)
![ISO 42001](https://img.shields.io/badge/ISO-42001%3A2023-violet)
![ISO 22301](https://img.shields.io/badge/ISO-22301%3A2019-orange)

> Desarrollado por un **ISO/IEC 27001:2022 Lead Auditor** e **ISO/IEC 42001:2023 Lead Auditor** certificado.

---

## ¿Qué es SENTINEL-GRC?

SENTINEL-GRC es una herramienta de línea de comandos para evaluar el nivel de madurez de controles GRC según las normas ISO más relevantes en ciberseguridad, gobernanza de IA y continuidad de negocio.

A diferencia de una hoja de cálculo estática, SENTINEL-GRC:

- **Guía la evaluación control por control** en modo interactivo
- **Calcula automáticamente** el score por dominio y el score global
- **Identifica y prioriza los GAPs** ordenados por nivel de madurez
- **Genera un informe completo en Markdown** con plan de acción incluido
- **Persiste el estado en JSON** — puedes versionar la evolución de madurez con Git
- **Permite reanudar** evaluaciones interrumpidas

---

## Normas soportadas

| Norma | Descripción | Controles |
|---|---|---|
| ISO/IEC 27001:2022 | Sistema de Gestión de Seguridad de la Información (SGSI) | 93 controles (Cláusulas 4-10 + Anexo A) |
| ISO/IEC 42001:2023 | Sistema de Gestión de IA (SGAI) | 27 controles + Annexo A |
| ISO 22301:2019 | Sistema de Gestión de Continuidad de Negocio (SGCN) | 26 controles |

---

## Escala de madurez

| Nivel | Nombre | Descripción |
|---|---|---|
| 0 | No definido | No existe ningún proceso, control o documentación |
| 1 | Inicial | Existe algo pero de forma informal o sin documentar |
| 2 | Parcial | Documentado pero incompleto o aplicado inconsistentemente |
| 3 | Definido | Completamente documentado, implementado y operativo |
| 4 | Optimizado | Medido, revisado y mejorado de forma continua |

---

## Uso

### Evaluación interactiva completa

```bash
python3 sentinel_grc.py --standard 27001 --org "Nombre de la empresa" --assessor "Tu nombre"
```

```bash
python3 sentinel_grc.py --standard 42001 --org "Nombre de la empresa"
```

```bash
python3 sentinel_grc.py --standard 22301 --org "Nombre de la empresa"
```

### Reanudar una evaluación interrumpida

```bash
python3 sentinel_grc.py --resume sentinel_27001_2026-07-05.json
```

### Generar informe Markdown desde evaluación existente

```bash
python3 sentinel_grc.py --report sentinel_27001_2026-07-05.json -o informe_madurez.md
```

### Ver resumen en terminal desde evaluación existente

```bash
python3 sentinel_grc.py --summary sentinel_27001_2026-07-05.json
```

### Convertir informe a PDF (requiere pandoc)

```bash
pandoc informe_madurez.md -o informe_madurez.pdf
```

---

## Output

```
sentinel_27001_YYYY-MM-DD.json          # Estado completo de la evaluación (versionable con Git)
sentinel_report_27001_YYYY-MM-DD.md    # Informe completo en Markdown con:
                                        #   - Resumen ejecutivo
                                        #   - Puntuación por dominio
                                        #   - GAPs priorizados
                                        #   - Plan de acción recomendado
                                        #   - Detalle de todos los controles
```

---

## Flujo de trabajo recomendado

```
1. Evaluación interactiva
   python3 sentinel_grc.py --standard 27001 --org "Empresa" --assessor "Tu nombre"
       ↓
2. Revisar resumen en terminal (automático al terminar)
       ↓
3. Generar informe Markdown (se pregunta al terminar)
       ↓
4. Compartir informe con la dirección / cliente
       ↓
5. Versionar el JSON en Git para tracking de evolución
   git add sentinel_27001_*.json && git commit -m "Evaluación Q3 2026"
       ↓
6. En el siguiente periodo, reanudar con --resume para ver la evolución
```

---

## Aviso

Esta herramienta es una ayuda para la autoevaluación de madurez GRC. No sustituye a una auditoría formal de certificación realizada por un organismo acreditado. Los resultados son orientativos y dependen de la honestidad y conocimiento del evaluador.

---

## Autor

**DonTrebor1 (Hacksparr0w)**

- ISO/IEC 27001:2022 Lead Auditor & Lead Implementer
- ISO/IEC 42001:2023 Lead Auditor & AI Governance Fundamentals
- Offensive Security Practitioner

[![HackTheBox](https://img.shields.io/badge/HackTheBox-Hacksparr0w-9fef00?logo=hackthebox)](https://app.hackthebox.com/profile/Hacksparr0w)
[![GitHub](https://img.shields.io/badge/GitHub-DonTrebor1-181717?logo=github)](https://github.com/DonTrebor1)
