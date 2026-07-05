#!/usr/bin/env python3
"""
███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗      ██████╗ ██████╗  ██████╗
██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║     ██╔════╝ ██╔══██╗██╔════╝
███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║     ██║  ███╗██████╔╝██║
╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║     ██║   ██║██╔══██╗██║
███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗╚██████╔╝██║  ██║╚██████╗
╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝ ╚═════╝

GRC Maturity Assessment Tool · ISO 27001:2022 · ISO 42001:2023 · ISO 22301:2019
DonTrebor1 (Hacksparr0w) · ISO/IEC 27001:2022 LA · ISO/IEC 42001:2023 LA
"""

import argparse
import json
import os
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path

# ─────────────────────────────────────────────────────────────────
# COLORES
# ─────────────────────────────────────────────────────────────────
class C:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    DIM    = "\033[2m"
    GREEN  = "\033[92m"
    RED    = "\033[91m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"
    VIOLET = "\033[95m"
    WHITE  = "\033[97m"
    BLUE   = "\033[94m"

WIDTH = 78

# ─────────────────────────────────────────────────────────────────
# CONTROLES ISO 27001:2022
# ─────────────────────────────────────────────────────────────────
ISO27001_CONTROLS = {
    "Cláusula 4 — Contexto de la organización": [
        ("4.1", "Comprensión de la organización y su contexto",
         "Análisis DAFO, partes interesadas, factores internos/externos"),
        ("4.2", "Comprensión de las necesidades y expectativas de las partes interesadas",
         "Registro de partes interesadas con requisitos y expectativas"),
        ("4.3", "Determinación del alcance del SGSI",
         "Documento de alcance firmado y aprobado"),
        ("4.4", "Sistema de Gestión de Seguridad de la Información",
         "Evidencia de implementación y operación del SGSI"),
    ],
    "Cláusula 5 — Liderazgo": [
        ("5.1", "Liderazgo y compromiso",
         "Actas de revisión por la dirección, recursos asignados"),
        ("5.2", "Política de seguridad de la información",
         "Política aprobada, publicada y comunicada"),
        ("5.3", "Roles, responsabilidades y autoridades",
         "Organigrama de seguridad, RACI, nombramientos formales"),
    ],
    "Cláusula 6 — Planificación": [
        ("6.1.1", "Acciones para tratar riesgos y oportunidades — General",
         "Metodología de gestión de riesgos documentada"),
        ("6.1.2", "Evaluación de riesgos de seguridad de la información",
         "Inventario de activos, evaluación de riesgos actualizada"),
        ("6.1.3", "Tratamiento de riesgos de seguridad de la información",
         "Plan de tratamiento de riesgos (PTR) aprobado"),
        ("6.2", "Objetivos de seguridad de la información",
         "Objetivos SMART documentados y comunicados"),
        ("6.3", "Planificación de los cambios",
         "Procedimiento de gestión del cambio operativo"),
    ],
    "Cláusula 7 — Soporte": [
        ("7.1", "Recursos",
         "Presupuesto de seguridad, personal asignado"),
        ("7.2", "Competencia",
         "Perfiles de puesto, formación completada, registros de competencia"),
        ("7.3", "Concienciación",
         "Plan de concienciación, registros de asistencia/completación"),
        ("7.4", "Comunicación",
         "Plan de comunicación interna y externa de seguridad"),
        ("7.5", "Información documentada",
         "Procedimiento de control de documentos, registro maestro"),
    ],
    "Cláusula 8 — Operación": [
        ("8.1", "Planificación y control operacional",
         "Procedimientos operativos documentados y revisados"),
        ("8.2", "Evaluación de riesgos de seguridad de la información",
         "Evaluaciones de riesgo periódicas realizadas"),
        ("8.3", "Tratamiento de riesgos de seguridad de la información",
         "PTR implementado, evidencia de controles aplicados"),
    ],
    "Cláusula 9 — Evaluación del desempeño": [
        ("9.1", "Seguimiento, medición, análisis y evaluación",
         "KPIs de seguridad, cuadro de mando, métricas definidas"),
        ("9.2", "Auditoría interna",
         "Plan de auditoría, informes de auditoría interna completados"),
        ("9.3", "Revisión por la dirección",
         "Actas de revisión por la dirección con todos los puntos requeridos"),
    ],
    "Cláusula 10 — Mejora": [
        ("10.1", "Mejora continua",
         "Registro de mejoras implementadas, acciones de mejora"),
        ("10.2", "No conformidades y acciones correctivas",
         "Registro de no conformidades, acciones correctivas cerradas"),
    ],
    "Anexo A — Controles Organizativos (A.5)": [
        ("A.5.1",  "Políticas de seguridad de la información",       "Políticas aprobadas, revisadas y comunicadas"),
        ("A.5.2",  "Roles y responsabilidades de seguridad",          "Responsabilidades documentadas y asignadas"),
        ("A.5.3",  "Segregación de funciones",                        "Matriz de incompatibilidades, evidencia de segregación"),
        ("A.5.4",  "Responsabilidades de la dirección",               "Compromisos formales de la dirección documentados"),
        ("A.5.5",  "Contacto con autoridades",                        "Procedimiento de contacto con autoridades definido"),
        ("A.5.6",  "Contacto con grupos de interés especial",         "Membresías, suscripciones a threat intelligence"),
        ("A.5.7",  "Inteligencia sobre amenazas",                     "Proceso de recopilación y análisis de threat intel"),
        ("A.5.8",  "Seguridad de la información en gestión de proyectos", "Checklist de seguridad en proyectos"),
        ("A.5.9",  "Inventario de activos de información",            "Inventario actualizado con propietario y clasificación"),
        ("A.5.10", "Uso aceptable de activos",                        "Política de uso aceptable firmada por usuarios"),
        ("A.5.11", "Devolución de activos",                           "Procedimiento de baja/devolución de activos"),
        ("A.5.12", "Clasificación de la información",                 "Esquema de clasificación definido y aplicado"),
        ("A.5.13", "Etiquetado de la información",                    "Procedimiento de etiquetado implementado"),
        ("A.5.14", "Transferencia de información",                    "Acuerdos de transferencia, procedimientos seguros"),
        ("A.5.15", "Control de acceso",                               "Política de control de acceso, revisiones periódicas"),
        ("A.5.16", "Gestión de identidades",                          "Proceso de alta/baja/modificación de usuarios"),
        ("A.5.17", "Información de autenticación",                    "Política de contraseñas, gestión de credenciales"),
        ("A.5.18", "Derechos de acceso",                              "Revisión periódica de accesos, principio mínimo privilegio"),
        ("A.5.19", "Seguridad en relaciones con proveedores",         "Política de proveedores, evaluación de riesgos"),
        ("A.5.20", "Seguridad en contratos con proveedores",          "Cláusulas de seguridad en contratos"),
        ("A.5.21", "Gestión de seguridad en cadena de suministro TIC", "Evaluación de seguridad de la cadena TIC"),
        ("A.5.22", "Seguimiento y revisión de servicios de proveedores", "Revisiones periódicas de proveedores"),
        ("A.5.23", "Seguridad en uso de servicios en la nube",        "Política cloud, evaluación de riesgos cloud"),
        ("A.5.24", "Planificación de gestión de incidentes",          "Procedimiento de gestión de incidentes definido"),
        ("A.5.25", "Evaluación y decisión sobre eventos de seguridad", "Criterios de clasificación de incidentes"),
        ("A.5.26", "Respuesta a incidentes de seguridad",             "Equipo de respuesta, playbooks definidos"),
        ("A.5.27", "Aprendizaje de los incidentes de seguridad",      "Registro de lecciones aprendidas, mejoras implementadas"),
        ("A.5.28", "Recopilación de evidencias",                      "Procedimiento forense, cadena de custodia"),
        ("A.5.29", "Seguridad de la información durante la interrupción", "Plan de continuidad para seguridad de la info"),
        ("A.5.30", "Preparación de las TIC para la continuidad del negocio", "RTO/RPO definidos, pruebas realizadas"),
        ("A.5.31", "Requisitos legales, estatutarios, reglamentarios y contractuales", "Registro legal actualizado"),
        ("A.5.32", "Derechos de propiedad intelectual",               "Política de licencias, inventario software"),
        ("A.5.33", "Protección de registros",                         "Política de retención, protección de registros"),
        ("A.5.34", "Privacidad y protección de datos personales",     "Registro de tratamientos, DPO si aplica"),
        ("A.5.35", "Revisión independiente de la seguridad de la información", "Auditorías externas o revisiones independientes"),
        ("A.5.36", "Cumplimiento de políticas y normas de seguridad", "Revisiones de cumplimiento periódicas"),
        ("A.5.37", "Procedimientos de operación documentados",        "Procedimientos operativos actualizados"),
    ],
    "Anexo A — Controles de Personas (A.6)": [
        ("A.6.1", "Investigación de antecedentes",          "Verificación de antecedentes en contratación"),
        ("A.6.2", "Términos y condiciones de empleo",       "Cláusulas de seguridad en contratos laborales"),
        ("A.6.3", "Concienciación, educación y formación",  "Plan de formación anual, registros de completación"),
        ("A.6.4", "Proceso disciplinario",                  "Procedimiento disciplinario por incumplimiento de seguridad"),
        ("A.6.5", "Responsabilidades tras la finalización del empleo", "Procedimiento de offboarding de seguridad"),
        ("A.6.6", "Acuerdos de confidencialidad",           "NDAs firmados por empleados y terceros"),
        ("A.6.7", "Trabajo remoto",                         "Política de teletrabajo, controles implementados"),
        ("A.6.8", "Comunicación de eventos de seguridad",   "Canal de reporte de incidentes definido y conocido"),
    ],
    "Anexo A — Controles Físicos (A.7)": [
        ("A.7.1", "Perímetros de seguridad física",         "Controles de acceso físico, áreas seguras definidas"),
        ("A.7.2", "Controles de entrada física",            "Registro de visitantes, control de acceso físico"),
        ("A.7.3", "Seguridad de oficinas, despachos e instalaciones", "Evaluación de seguridad física realizada"),
        ("A.7.4", "Monitorización de la seguridad física",  "CCTV, alarmas, registros de acceso físico"),
        ("A.7.5", "Protección contra amenazas físicas y ambientales", "Protección contra incendio, agua, temperatura"),
        ("A.7.6", "Trabajo en áreas seguras",               "Procedimientos para trabajo en áreas seguras"),
        ("A.7.7", "Puesto de trabajo despejado y pantalla limpia", "Política de clear desk/screen implementada"),
        ("A.7.8", "Ubicación y protección de los equipos",  "Inventario físico, racks, CPD protegido"),
        ("A.7.9", "Seguridad de activos fuera de las instalaciones", "Política de equipos en movilidad"),
        ("A.7.10", "Medios de almacenamiento",              "Política de cifrado de medios extraíbles"),
        ("A.7.11", "Servicios de suministro",               "SAI, generadores, redundancia eléctrica"),
        ("A.7.12", "Seguridad del cableado",                "Documentación de cableado, protección física"),
        ("A.7.13", "Mantenimiento de los equipos",          "Registros de mantenimiento, autorizaciones"),
        ("A.7.14", "Eliminación segura o reutilización de equipos", "Procedimiento de borrado seguro certificado"),
    ],
    "Anexo A — Controles Tecnológicos (A.8)": [
        ("A.8.1",  "Dispositivos de usuario final",         "Política de endpoints, MDM, cifrado de disco"),
        ("A.8.2",  "Derechos de acceso privilegiado",       "PAM, revisión de cuentas privilegiadas"),
        ("A.8.3",  "Restricción de acceso a la información", "Control de acceso basado en roles (RBAC)"),
        ("A.8.4",  "Acceso al código fuente",               "Control de acceso a repositorios, code review"),
        ("A.8.5",  "Autenticación segura",                  "MFA implementado, política de autenticación"),
        ("A.8.6",  "Gestión de la capacidad",               "Monitorización de capacidad, alertas definidas"),
        ("A.8.7",  "Protección contra malware",             "Antivirus/EDR desplegado, actualizaciones automáticas"),
        ("A.8.8",  "Gestión de vulnerabilidades técnicas",  "Proceso de gestión de vulnerabilidades, SLA de parcheo"),
        ("A.8.9",  "Gestión de la configuración",           "Baseline de configuración, hardening aplicado"),
        ("A.8.10", "Eliminación de información",            "Procedimiento de borrado seguro de datos"),
        ("A.8.11", "Enmascaramiento de datos",              "Data masking en entornos no productivos"),
        ("A.8.12", "Prevención de fuga de datos",           "DLP implementado, monitorización de exfiltración"),
        ("A.8.13", "Copia de seguridad de la información",  "Política de backup, pruebas de restauración"),
        ("A.8.14", "Redundancia de instalaciones de TI",    "Arquitectura redundante, HA documentado"),
        ("A.8.15", "Registro de actividad",                 "Logs centralizados, SIEM, retención definida"),
        ("A.8.16", "Actividades de monitorización",         "SOC o monitorización 24/7, alertas configuradas"),
        ("A.8.17", "Sincronización de relojes",             "NTP sincronizado en todos los sistemas"),
        ("A.8.18", "Uso de programas de utilidades privilegiadas", "Control de herramientas de administración"),
        ("A.8.19", "Instalación de software en sistemas operativos", "Política de instalación de software, whitelist"),
        ("A.8.20", "Seguridad en redes",                    "Segmentación de red, firewalls, documentación"),
        ("A.8.21", "Seguridad de los servicios de red",     "Acuerdos de nivel de servicio de red, controles"),
        ("A.8.22", "Separación de redes",                   "VLAN, DMZ, microsegmentación implementada"),
        ("A.8.23", "Filtrado web",                          "Proxy, filtrado de contenido, lista negra"),
        ("A.8.24", "Uso de criptografía",                   "Política criptográfica, algoritmos aprobados"),
        ("A.8.25", "Ciclo de vida de desarrollo seguro",    "S-SDLC, revisión de seguridad en desarrollo"),
        ("A.8.26", "Requisitos de seguridad de la aplicación", "Requisitos de seguridad en especificaciones"),
        ("A.8.27", "Principios de ingeniería de sistemas seguros", "Secure by design, threat modeling"),
        ("A.8.28", "Codificación segura",                   "Estándares de codificación segura, SAST/DAST"),
        ("A.8.29", "Pruebas de seguridad en desarrollo y aceptación", "Pentesting, pruebas de seguridad en UAT"),
        ("A.8.30", "Desarrollo externalizado",              "Controles de seguridad en desarrollo externalizado"),
        ("A.8.31", "Separación de entornos de desarrollo, prueba y producción", "Entornos separados, no hay datos reales en test"),
        ("A.8.32", "Gestión del cambio",                    "Proceso de cambio formal, aprobaciones documentadas"),
        ("A.8.33", "Información de prueba",                 "Política de datos de prueba, anonimización"),
        ("A.8.34", "Protección de los sistemas de información durante las pruebas de auditoría", "Acuerdos de auditoría, impacto controlado"),
    ],
}

# ─────────────────────────────────────────────────────────────────
# CONTROLES ISO 42001:2023
# ─────────────────────────────────────────────────────────────────
ISO42001_CONTROLS = {
    "Cláusula 4 — Contexto de la organización": [
        ("4.1", "Comprensión de la organización y su contexto (IA)",
         "Análisis del contexto específico para sistemas de IA"),
        ("4.2", "Comprensión de las partes interesadas (IA)",
         "Registro de partes interesadas con expectativas sobre IA"),
        ("4.3", "Determinación del alcance del SGAI",
         "Alcance del Sistema de Gestión de IA documentado"),
        ("4.4", "Sistema de Gestión de IA",
         "SGAI implementado y operativo"),
    ],
    "Cláusula 5 — Liderazgo (IA)": [
        ("5.1", "Liderazgo y compromiso en IA",
         "Compromiso formal de la dirección con la gobernanza de IA"),
        ("5.2", "Política de IA",
         "Política de IA aprobada, publicada y comunicada"),
        ("5.3", "Roles y responsabilidades en IA",
         "Responsable de IA nombrado, responsabilidades claras"),
    ],
    "Cláusula 6 — Planificación (IA)": [
        ("6.1", "Acciones para tratar riesgos y oportunidades en IA",
         "Metodología de riesgos de IA documentada"),
        ("6.1.2", "Evaluación de impacto de IA",
         "AI Impact Assessment (AIIA) realizado para sistemas de IA"),
        ("6.2", "Objetivos del SGAI",
         "Objetivos de gobernanza de IA definidos y medibles"),
    ],
    "Cláusula 7 — Soporte (IA)": [
        ("7.1", "Recursos para IA",
         "Recursos humanos y técnicos asignados al SGAI"),
        ("7.2", "Competencia en IA",
         "Formación en ética de IA, registros de competencia"),
        ("7.3", "Concienciación sobre IA",
         "Plan de concienciación sobre uso responsable de IA"),
        ("7.4", "Comunicación sobre IA",
         "Plan de comunicación sobre gobernanza de IA"),
        ("7.5", "Documentación del SGAI",
         "Documentación controlada del sistema de gestión de IA"),
    ],
    "Cláusula 8 — Operación (IA)": [
        ("8.1", "Planificación y control operacional de IA",
         "Procedimientos operativos para sistemas de IA"),
        ("8.2", "Evaluación de riesgos de IA",
         "Evaluaciones periódicas de riesgos de sistemas IA"),
        ("8.3", "Tratamiento de riesgos de IA",
         "Plan de tratamiento de riesgos de IA implementado"),
        ("8.4", "Evaluación de impacto de sistemas de IA",
         "AIIA documentado para cada sistema de IA en scope"),
    ],
    "Cláusula 9 — Evaluación del desempeño (IA)": [
        ("9.1", "Seguimiento y medición de IA",
         "KPIs de gobernanza de IA, métricas de rendimiento"),
        ("9.2", "Auditoría interna del SGAI",
         "Plan de auditoría de IA, informes completados"),
        ("9.3", "Revisión por la dirección del SGAI",
         "Actas de revisión del SGAI con todos los puntos requeridos"),
    ],
    "Cláusula 10 — Mejora (IA)": [
        ("10.1", "Mejora continua del SGAI",
         "Registro de mejoras en gobernanza de IA"),
        ("10.2", "No conformidades en IA",
         "Registro de no conformidades de IA, acciones correctivas"),
    ],
    "Anexo A — Controles de Gobernanza de IA": [
        ("A.2.2", "Roles y responsabilidades de IA",              "Propietarios de sistemas IA definidos"),
        ("A.2.3", "Impacto en individuos y sociedad",             "Análisis de impacto social de sistemas IA"),
        ("A.2.4", "Consideraciones del ciclo de vida de IA",      "Ciclo de vida de sistemas IA documentado"),
        ("A.2.5", "Recursos de IA",                               "Inventario de sistemas de IA con propietario"),
        ("A.2.6", "Evaluación de impacto de sistemas de IA",      "AIIA completado y aprobado"),
        ("A.3.2", "Objetivos y restricciones del sistema de IA",  "Especificaciones funcionales y de seguridad de IA"),
        ("A.3.3", "Especificaciones del sistema de IA",           "Documentación técnica de sistemas IA"),
        ("A.4.2", "Proceso de datos para IA",                     "Política de datos de entrenamiento, calidad de datos"),
        ("A.4.3", "Adquisición de datos para IA",                 "Procedimiento de adquisición y validación de datos"),
        ("A.4.4", "Protección de datos en IA",                    "Privacidad en datos de entrenamiento y uso"),
        ("A.5.2", "Entornos de desarrollo de IA",                 "Entornos seguros para desarrollo de modelos IA"),
        ("A.5.3", "Gestión del riesgo en sistemas de IA",         "Proceso de gestión de riesgos específico para IA"),
        ("A.5.4", "Documentación del sistema de IA",              "Tarjeta de modelo, documentación técnica completa"),
        ("A.5.5", "Registro del sistema de IA",                   "Registro centralizado de sistemas IA en uso"),
        ("A.5.6", "Verificación y validación de sistemas de IA",  "Pruebas de sesgo, robustez, validación de modelos"),
        ("A.5.7", "Monitorización del rendimiento de IA",         "Monitorización de deriva de modelo en producción"),
        ("A.5.8", "Retroalimentación y gestión de incidentes IA", "Canal de reporte de incidentes de IA"),
        ("A.6.1", "Uso responsable de IA",                        "Política de uso responsable de IA implementada"),
        ("A.6.2", "Transparencia en IA",                          "Documentación de decisiones de IA, explicabilidad"),
        ("A.6.2.3", "Comunicación sobre IA a partes interesadas", "Comunicaciones sobre uso de IA publicadas"),
    ],
}

# ─────────────────────────────────────────────────────────────────
# CONTROLES ISO 22301:2019
# ─────────────────────────────────────────────────────────────────
ISO22301_CONTROLS = {
    "Cláusula 4 — Contexto de la organización": [
        ("4.1", "Comprensión de la organización (BCM)",
         "Contexto interno y externo para continuidad de negocio"),
        ("4.2", "Necesidades y expectativas de partes interesadas (BCM)",
         "Registro de partes interesadas con requisitos de continuidad"),
        ("4.3", "Alcance del SGCN",
         "Documento de alcance del Sistema de Gestión de Continuidad"),
        ("4.4", "Sistema de Gestión de Continuidad de Negocio",
         "SGCN implementado y operativo"),
    ],
    "Cláusula 5 — Liderazgo (BCM)": [
        ("5.1", "Liderazgo y compromiso en BCM",
         "Patrocinio de la dirección, recursos asignados"),
        ("5.2", "Política de continuidad de negocio",
         "Política BCM aprobada y comunicada"),
        ("5.3", "Roles en BCM",
         "BCM Manager nombrado, equipo de crisis definido"),
    ],
    "Cláusula 6 — Planificación (BCM)": [
        ("6.1", "Acciones para tratar riesgos (BCM)",
         "Registro de riesgos de continuidad"),
        ("6.2", "Objetivos de continuidad de negocio",
         "RTO/RPO definidos y aprobados por la dirección"),
    ],
    "Cláusula 7 — Soporte (BCM)": [
        ("7.1", "Recursos BCM",
         "Recursos humanos, técnicos y financieros asignados"),
        ("7.2", "Competencia BCM",
         "Formación en BCM, certificaciones del equipo"),
        ("7.3", "Concienciación BCM",
         "Plan de concienciación sobre continuidad"),
        ("7.4", "Comunicación BCM",
         "Plan de comunicación en crisis, árbol de llamadas"),
        ("7.5", "Documentación BCM",
         "Documentación controlada del SGCN"),
    ],
    "Cláusula 8 — Operación (BCM)": [
        ("8.1", "Planificación y control operacional BCM",
         "Procedimientos operativos de continuidad"),
        ("8.2", "Análisis de Impacto en el Negocio (BIA)",
         "BIA completado, procesos críticos identificados con RTO/RPO"),
        ("8.3", "Evaluación de riesgos de continuidad",
         "Evaluación de amenazas para procesos críticos"),
        ("8.4.1", "Estrategias y soluciones de continuidad",
         "Estrategias de continuidad definidas y aprobadas"),
        ("8.4.2", "Establecimiento de planes de continuidad",
         "BCP documentado y actualizado"),
        ("8.4.3", "Procedimientos de respuesta a incidentes",
         "Procedimientos de activación y respuesta a incidentes"),
        ("8.4.4", "Planes de recuperación",
         "DRP documentado con pasos de recuperación técnica"),
        ("8.4.5", "Plan de comunicación en crisis",
         "Crisis Communication Plan con portavoces y mensajes clave"),
        ("8.5", "Ejercicios y pruebas",
         "Ejercicios realizados, actas y lecciones aprendidas"),
    ],
    "Cláusula 9 — Evaluación del desempeño (BCM)": [
        ("9.1", "Seguimiento, medición y evaluación BCM",
         "KPIs de continuidad, informes periódicos"),
        ("9.2", "Auditoría interna BCM",
         "Plan de auditoría BCM, informes de auditoría"),
        ("9.3", "Revisión por la dirección BCM",
         "Actas de revisión del SGCN"),
    ],
    "Cláusula 10 — Mejora (BCM)": [
        ("10.1", "No conformidades y acciones correctivas BCM",
         "Registro de no conformidades BCM, acciones cerradas"),
        ("10.2", "Mejora continua BCM",
         "Plan de mejora continua del SGCN"),
    ],
}

STANDARDS = {
    "27001": ("ISO/IEC 27001:2022", ISO27001_CONTROLS),
    "42001": ("ISO/IEC 42001:2023", ISO42001_CONTROLS),
    "22301": ("ISO 22301:2019",     ISO22301_CONTROLS),
}

MATURITY_LEVELS = {
    0: ("No definido",  C.RED,    "No existe ningún proceso, control o documentación"),
    1: ("Inicial",      C.RED,    "Existe algo pero de forma informal o sin documentar"),
    2: ("Parcial",      C.YELLOW, "Documentado pero incompleto o aplicado inconsistentemente"),
    3: ("Definido",     C.GREEN,  "Completamente documentado, implementado y operativo"),
    4: ("Optimizado",   C.BLUE,   "Medido, revisado y mejorado de forma continua"),
}

# ─────────────────────────────────────────────────────────────────
# HELPERS VISUALES
# ─────────────────────────────────────────────────────────────────
def banner():
    print(f"""{C.BLUE}{C.BOLD}
███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗      ██████╗ ██████╗  ██████╗
██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║     ██╔════╝ ██╔══██╗██╔════╝
███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║     ██║  ███╗██████╔╝██║
╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║     ██║   ██║██╔══██╗██║
███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗╚██████╔╝██║  ██║╚██████╗
╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝ ╚═════╝{C.RESET}
{C.DIM}  GRC Maturity Assessment Tool · ISO 27001:2022 · ISO 42001:2023 · ISO 22301:2019{C.RESET}
{C.DIM}  DonTrebor1 (Hacksparr0w) · ISO/IEC 27001:2022 LA · ISO/IEC 42001:2023 LA{C.RESET}
""")

def section_header(title: str):
    line = "─" * WIDTH
    print(f"\n{C.BLUE}{line}{C.RESET}")
    print(f"{C.BLUE}{C.BOLD}  {title}{C.RESET}")
    print(f"{C.BLUE}{line}{C.RESET}\n")

def maturity_bar(score: float, max_score: float = 4.0, width: int = 20) -> str:
    if max_score == 0:
        pct = 0
    else:
        pct = score / max_score
    filled = int(pct * width)
    empty  = width - filled

    if pct >= 0.75:
        color = C.GREEN
    elif pct >= 0.50:
        color = C.YELLOW
    else:
        color = C.RED

    bar = f"{color}{'█' * filled}{'░' * empty}{C.RESET}"
    return f"{bar} {color}{score:.1f}/4.0{C.RESET} ({pct*100:.0f}%)"

def maturity_color(level: int) -> str:
    _, color, _ = MATURITY_LEVELS.get(level, (None, C.DIM, None))
    return color

# ─────────────────────────────────────────────────────────────────
# CONTEXTO DE EVALUACIÓN
# ─────────────────────────────────────────────────────────────────
@dataclass
class Assessment:
    standard:     str  = ""
    standard_name:str  = ""
    organization: str  = ""
    assessor:     str  = ""
    date:         str  = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    scores:       dict = field(default_factory=dict)
    evidence:     dict = field(default_factory=dict)
    notes:        dict = field(default_factory=dict)

    def save(self, path: str):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(asdict(self), f, indent=2, ensure_ascii=False)

    @classmethod
    def load(cls, path: str) -> "Assessment":
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return cls(**data)

    def domain_score(self, domain: str, controls: list) -> float:
        ids = [c[0] for c in controls]
        scored = [self.scores[i] for i in ids if i in self.scores]
        if not scored:
            return 0.0
        return sum(scored) / len(scored)

    def overall_score(self, all_controls: dict) -> float:
        all_scores = []
        for domain, controls in all_controls.items():
            for ctrl_id, _, _ in controls:
                if ctrl_id in self.scores:
                    all_scores.append(self.scores[ctrl_id])
        if not all_scores:
            return 0.0
        return sum(all_scores) / len(all_scores)

    def gap_controls(self, all_controls: dict, threshold: int = 2) -> list:
        gaps = []
        for domain, controls in all_controls.items():
            for ctrl_id, ctrl_name, evidence_req in controls:
                score = self.scores.get(ctrl_id, -1)
                if score != -1 and score <= threshold:
                    gaps.append((score, ctrl_id, ctrl_name, domain, evidence_req))
        return sorted(gaps, key=lambda x: x[0])

    def completion_rate(self, all_controls: dict) -> float:
        total = sum(len(v) for v in all_controls.values())
        done  = len(self.scores)
        return (done / total * 100) if total > 0 else 0

# ─────────────────────────────────────────────────────────────────
# MOTOR DE EVALUACIÓN INTERACTIVA
# ─────────────────────────────────────────────────────────────────
def run_assessment(standard_key: str, org: str, assessor: str,
                   resume_path: str = None) -> Assessment:
    standard_name, controls = STANDARDS[standard_key]

    if resume_path and Path(resume_path).exists():
        assessment = Assessment.load(resume_path)
        print(f"\n  {C.GREEN}✔{C.RESET}  Evaluación restaurada — {len(assessment.scores)} controles ya evaluados")
    else:
        assessment = Assessment(
            standard=standard_key,
            standard_name=standard_name,
            organization=org,
            assessor=assessor,
        )

    total_controls = sum(len(v) for v in controls.values())
    evaluated = len(assessment.scores)

    print(f"\n  {C.BLUE}Norma:{C.RESET}        {standard_name}")
    print(f"  {C.BLUE}Organización:{C.RESET} {org}")
    print(f"  {C.BLUE}Evaluador:{C.RESET}    {assessor}")
    print(f"  {C.BLUE}Progreso:{C.RESET}     {evaluated}/{total_controls} controles evaluados")
    print(f"\n  {C.DIM}Escala de madurez:{C.RESET}")
    for level, (name, color, desc) in MATURITY_LEVELS.items():
        print(f"    {color}{C.BOLD}[{level}]{C.RESET} {name:<12} — {C.DIM}{desc}{C.RESET}")

    print(f"\n  {C.DIM}Pulsa Enter sin valor para saltar un control.{C.RESET}")
    print(f"  {C.DIM}Escribe 'q' para guardar y salir.{C.RESET}\n")

    save_path = f"sentinel_{standard_key}_{datetime.now().strftime('%Y%m%d')}.json"
    ctrl_count = 0

    for domain, ctrl_list in controls.items():
        section_header(domain)

        for ctrl_id, ctrl_name, evidence_req in ctrl_list:
            ctrl_count += 1

            if ctrl_id in assessment.scores:
                existing = assessment.scores[ctrl_id]
                _, color, _ = MATURITY_LEVELS.get(existing, (None, C.DIM, None))
                print(f"  {C.DIM}[{ctrl_count}/{total_controls}]{C.RESET}  "
                      f"{C.BOLD}{ctrl_id}{C.RESET}  {ctrl_name}")
                print(f"  {C.DIM}Ya evaluado:{C.RESET} {color}{existing} — {MATURITY_LEVELS[existing][0]}{C.RESET}")
                reevaluate = input(f"  ¿Reevaluar? (Enter=no, s=sí): ").strip().lower()
                if reevaluate != "s":
                    print()
                    continue

            print(f"\n  {C.BLUE}{C.BOLD}[{ctrl_count}/{total_controls}]{C.RESET}  "
                  f"{C.BOLD}{ctrl_id}{C.RESET}  —  {ctrl_name}")
            print(f"  {C.DIM}Evidencia requerida:{C.RESET} {evidence_req}")

            while True:
                try:
                    raw = input(f"\n  Puntuación [0-4] (Enter=saltar, q=guardar y salir): ").strip()
                    if raw.lower() == "q":
                        assessment.save(save_path)
                        print(f"\n  {C.GREEN}✔{C.RESET}  Guardado en {save_path}")
                        return assessment
                    if raw == "":
                        break
                    score = int(raw)
                    if 0 <= score <= 4:
                        assessment.scores[ctrl_id] = score
                        _, color, label = MATURITY_LEVELS[score]
                        print(f"  {color}✔  {score} — {label}{C.RESET}")

                        evidence = input(f"  Evidencia disponible (Enter=omitir): ").strip()
                        if evidence:
                            assessment.evidence[ctrl_id] = evidence

                        note = input(f"  Observaciones / GAP (Enter=omitir): ").strip()
                        if note:
                            assessment.notes[ctrl_id] = note

                        print()
                        break
                    else:
                        print(f"  {C.RED}Introduce un valor entre 0 y 4{C.RESET}")
                except ValueError:
                    print(f"  {C.RED}Introduce un número entre 0 y 4{C.RESET}")
                except KeyboardInterrupt:
                    print(f"\n  {C.YELLOW}Guardando...{C.RESET}")
                    assessment.save(save_path)
                    return assessment

    assessment.save(save_path)
    print(f"\n  {C.GREEN}✔{C.RESET}  Evaluación completada. Guardada en {save_path}")
    return assessment

# ─────────────────────────────────────────────────────────────────
# GENERACIÓN DE INFORME
# ─────────────────────────────────────────────────────────────────
def generate_report(assessment: Assessment, output_path: str = None):
    _, controls = STANDARDS[assessment.standard]
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    if not output_path:
        output_path = f"sentinel_report_{assessment.standard}_{assessment.date}.md"

    overall = assessment.overall_score(controls)
    completion = assessment.completion_rate(controls)
    gaps = assessment.gap_controls(controls)

    lines = []
    lines.append(f"# SENTINEL-GRC — Informe de Evaluación de Madurez")
    lines.append(f"\n**Norma:** {assessment.standard_name}  ")
    lines.append(f"**Organización:** {assessment.organization}  ")
    lines.append(f"**Evaluador:** {assessment.assessor}  ")
    lines.append(f"**Fecha:** {assessment.date}  ")
    lines.append(f"**Generado:** {now}  \n")
    lines.append("---\n")

    lines.append(f"## Resumen Ejecutivo\n")
    pct = (overall / 4.0) * 100
    if pct >= 75:
        status = "✅ NIVEL ALTO — Organización con controles maduros"
    elif pct >= 50:
        status = "⚠️ NIVEL MEDIO — Controles parcialmente implementados"
    else:
        status = "❌ NIVEL BAJO — Controles deficientes, acción inmediata requerida"

    lines.append(f"| Métrica | Valor |")
    lines.append(f"|---|---|")
    lines.append(f"| Puntuación global | {overall:.2f} / 4.00 ({pct:.0f}%) |")
    lines.append(f"| Controles evaluados | {len(assessment.scores)} / {sum(len(v) for v in controls.values())} ({completion:.0f}%) |")
    lines.append(f"| Controles con GAP (≤2) | {len(gaps)} |")
    lines.append(f"| Estado general | {status} |\n")

    lines.append("---\n")
    lines.append("## Puntuación por Dominio\n")
    lines.append("| Dominio | Puntuación | Nivel |")
    lines.append("|---|---|---|")

    for domain, ctrl_list in controls.items():
        score = assessment.domain_score(domain, ctrl_list)
        pct_d = (score / 4.0) * 100
        if pct_d >= 75:
            nivel = "🟢 Alto"
        elif pct_d >= 50:
            nivel = "🟡 Medio"
        elif pct_d > 0:
            nivel = "🔴 Bajo"
        else:
            nivel = "⚪ Sin evaluar"
        short_domain = domain[:50] + "..." if len(domain) > 50 else domain
        lines.append(f"| {short_domain} | {score:.2f}/4.00 ({pct_d:.0f}%) | {nivel} |")

    lines.append("\n---\n")
    lines.append("## GAPs Prioritarios (controles con puntuación ≤ 2)\n")

    if not gaps:
        lines.append("✅ No se identificaron GAPs críticos.\n")
    else:
        lines.append(f"Se identificaron **{len(gaps)} controles** con nivel de madurez insuficiente:\n")
        lines.append("| Prioridad | ID | Control | Dominio | Nivel | Evidencia requerida |")
        lines.append("|---|---|---|---|---|---|")
        for i, (score, ctrl_id, ctrl_name, domain, evidence_req) in enumerate(gaps, 1):
            level_name = MATURITY_LEVELS.get(score, ("?", "", ""))[0]
            short_domain = domain.split("—")[-1].strip()[:30]
            short_name = ctrl_name[:40] + "..." if len(ctrl_name) > 40 else ctrl_name
            lines.append(f"| {i} | {ctrl_id} | {short_name} | {short_domain} | {score} — {level_name} | {evidence_req[:50]}... |")

    lines.append("\n---\n")
    lines.append("## Detalle por Dominio\n")

    for domain, ctrl_list in controls.items():
        domain_score = assessment.domain_score(domain, ctrl_list)
        lines.append(f"### {domain}\n")
        lines.append(f"**Puntuación del dominio:** {domain_score:.2f}/4.00\n")
        lines.append("| ID | Control | Puntuación | Nivel | Evidencia disponible | Observaciones |")
        lines.append("|---|---|---|---|---|---|")

        for ctrl_id, ctrl_name, _ in ctrl_list:
            score = assessment.scores.get(ctrl_id, "—")
            if score == "—":
                level_name = "Sin evaluar"
            else:
                level_name = MATURITY_LEVELS.get(score, ("?", "", ""))[0]
            evidence = assessment.evidence.get(ctrl_id, "—")
            note     = assessment.notes.get(ctrl_id, "—")
            short_name = ctrl_name[:35] + "..." if len(ctrl_name) > 35 else ctrl_name
            lines.append(f"| {ctrl_id} | {short_name} | {score} | {level_name} | {evidence[:30] if evidence != '—' else '—'} | {note[:30] if note != '—' else '—'} |")
        lines.append("")

    lines.append("---\n")
    lines.append("## Plan de Acción Recomendado\n")
    lines.append("Acciones prioritarias basadas en los GAPs identificados:\n")

    for i, (score, ctrl_id, ctrl_name, domain, evidence_req) in enumerate(gaps[:10], 1):
        lines.append(f"**{i}. {ctrl_id} — {ctrl_name}**  ")
        lines.append(f"- Puntuación actual: {score}/4 ({MATURITY_LEVELS.get(score,('?','',''))[0]})")
        lines.append(f"- Evidencia requerida: {evidence_req}")
        note = assessment.notes.get(ctrl_id, "")
        if note:
            lines.append(f"- Observaciones: {note}")
        lines.append(f"- Responsable: ___________________")
        lines.append(f"- Fecha objetivo: ___________________\n")

    lines.append("---\n")
    lines.append(f"*Informe generado con SENTINEL-GRC · DonTrebor1 (Hacksparr0w)*  ")
    lines.append(f"*ISO/IEC 27001:2022 LA · ISO/IEC 42001:2023 LA*")

    report_content = "\n".join(lines)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report_content)

    return output_path

# ─────────────────────────────────────────────────────────────────
# MOSTRAR RESUMEN EN TERMINAL
# ─────────────────────────────────────────────────────────────────
def show_summary(assessment: Assessment):
    _, controls = STANDARDS[assessment.standard]
    overall = assessment.overall_score(controls)
    completion = assessment.completion_rate(controls)
    gaps = assessment.gap_controls(controls)

    line = "═" * WIDTH
    print(f"\n{C.BLUE}{C.BOLD}{line}{C.RESET}")
    print(f"{C.BLUE}{C.BOLD}  SENTINEL-GRC — RESUMEN DE EVALUACIÓN{C.RESET}")
    print(f"{C.BLUE}{C.BOLD}{line}{C.RESET}\n")

    print(f"  {C.DIM}Norma:{C.RESET}         {assessment.standard_name}")
    print(f"  {C.DIM}Organización:{C.RESET}  {assessment.organization}")
    print(f"  {C.DIM}Evaluador:{C.RESET}     {assessment.assessor}")
    print(f"  {C.DIM}Fecha:{C.RESET}         {assessment.date}\n")

    print(f"  {C.BOLD}Puntuación global:{C.RESET}  {maturity_bar(overall)}")
    print(f"  {C.BOLD}Completitud:{C.RESET}        {completion:.0f}% de controles evaluados\n")

    section_header("PUNTUACIÓN POR DOMINIO")
    for domain, ctrl_list in controls.items():
        score = assessment.domain_score(domain, ctrl_list)
        short = domain[:45] + "..." if len(domain) > 45 else domain
        print(f"  {C.DIM}{short:<50}{C.RESET}  {maturity_bar(score, width=15)}")

    if gaps:
        section_header(f"TOP GAPs PRIORITARIOS ({len(gaps)} controles ≤ 2)")
        for score, ctrl_id, ctrl_name, domain, evidence_req in gaps[:10]:
            color = C.RED if score <= 1 else C.YELLOW
            short_name = ctrl_name[:45] + "..." if len(ctrl_name) > 45 else ctrl_name
            print(f"  {color}[{score}]{C.RESET}  {C.BOLD}{ctrl_id}{C.RESET}  {short_name}")
            print(f"       {C.DIM}→ Evidencia requerida: {evidence_req[:60]}{C.RESET}\n")

    print(f"\n{C.BLUE}{C.BOLD}{line}{C.RESET}\n")

# ─────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────
def main():
    banner()

    parser = argparse.ArgumentParser(
        description="SENTINEL-GRC — GRC Maturity Assessment · ISO 27001 · ISO 42001 · ISO 22301",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("--standard", choices=["27001", "42001", "22301"],
                        help="Norma a evaluar: 27001 / 42001 / 22301")
    parser.add_argument("--org",      help="Nombre de la organización a evaluar")
    parser.add_argument("--assessor", help="Nombre del evaluador",
                        default="DonTrebor1 (Hacksparr0w)")
    parser.add_argument("--resume",   help="Reanudar evaluación desde fichero JSON")
    parser.add_argument("--report",   help="Generar informe Markdown desde fichero JSON existente")
    parser.add_argument("--summary",  help="Mostrar resumen desde fichero JSON existente")
    parser.add_argument("-o",         help="Nombre del fichero de output del informe")

    args = parser.parse_args()

    # Modo: solo generar informe
    if args.report:
        assessment = Assessment.load(args.report)
        out = generate_report(assessment, args.o)
        print(f"\n  {C.GREEN}✔{C.RESET}  Informe generado → {C.WHITE}{out}{C.RESET}\n")
        return

    # Modo: solo mostrar resumen
    if args.summary:
        assessment = Assessment.load(args.summary)
        show_summary(assessment)
        return

    # Modo: evaluación interactiva
    if not args.standard:
        print(f"  {C.BLUE}Normas disponibles:{C.RESET}\n")
        for key, (name, _) in STANDARDS.items():
            print(f"    {C.BOLD}--standard {key}{C.RESET}  →  {name}")
        print(f"\n  Ejemplo: python3 sentinel_grc.py --standard 27001 --org 'Mi Empresa' --assessor 'Tu Nombre'")
        print(f"  Ejemplo: python3 sentinel_grc.py --standard 42001 --org 'Mi Empresa'\n")
        return

    if not args.org and not args.resume:
        print(f"  {C.RED}✘{C.RESET}  Se requiere --org 'Nombre de la organización'")
        return

    org = args.org or "Organización"

    # Lanzar evaluación
    assessment = run_assessment(
        standard_key=args.standard,
        org=org,
        assessor=args.assessor,
        resume_path=args.resume,
    )

    # Mostrar resumen en terminal
    show_summary(assessment)

    # Generar informe Markdown
    generate_yn = input("  ¿Generar informe Markdown? (s/Enter=sí, n=no): ").strip().lower()
    if generate_yn != "n":
        report_path = generate_report(assessment, args.o)
        print(f"\n  {C.GREEN}✔{C.RESET}  Informe guardado → {C.WHITE}{report_path}{C.RESET}")
        print(f"  {C.DIM}Puedes convertirlo a PDF con: pandoc {report_path} -o informe.pdf{C.RESET}\n")

if __name__ == "__main__":
    main()
