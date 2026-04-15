# Plan de Pruebas de Regresión

## PPR-BrokenTunes-v1.0

---

## Información del Documento

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Documento** | Plan de Pruebas de Regresión |
| **Versión** | 1.0 |
| **Fecha** | 2026-02-05 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |

---

## 1. Propósito

Verificar que cualquier cambio realizado al sistema (corrección de bugs, nuevas funcionalidades, adaptaciones o mantenimiento preventivo) no introduce nuevos errores ni afecta las funcionalidades existentes.

---

## 2. Alcance

Este plan cubre las funcionalidades principales del sistema Broken Tunes:

| Área | Funcionalidades Cubiertas |
|------|---------------------------|
| Infraestructura | Rutas base, archivos estáticos, manejo de errores |
| API de Canciones | Listado, reproducción, streaming de audio |
| API de Backups | Creación, listado, reproducción de respaldos |
| Autenticación | Login, validación de credenciales |
| Script de Carga | Importación de archivos MP3 y Base64 |

**Total de Pruebas:** 50 casos de prueba unitarios

---

## 3. Frecuencia de Ejecución

| Momento | Tipo | Responsable |
|---------|------|-------------|
| Antes de merge a `dev` | Manual | Desarrollador |
| Antes de merge a `main` | Manual | QA / Equipo |
| Antes de despliegue | Manual | Equipo completo |
| Semanalmente | Revisión | Líder de equipo |

---

## 4. Herramientas

| Herramienta | Uso |
|-------------|-----|
| Navegador web (Chrome/Firefox) | Pruebas de interfaz |
| Postman / curl | Pruebas de API |
| Terminal | Ejecución de scripts |
| MySQL Workbench | Verificación de datos |

---

## 5. Documentos Relacionados

| Documento | Descripción | Ubicación |
|-----------|-------------|-----------|
| Matriz de Pruebas | Lista de 50 casos de prueba | [MATRIZ_PRUEBAS.md](./MATRIZ_PRUEBAS.md) |
| Registro de Pruebas | Logs y evidencia de ejecución | [REGISTRO_PRUEBAS.md](./REGISTRO_PRUEBAS.md) |

---

## 6. Procedimiento de Ejecución

### Paso 1: Preparar el entorno
1. Verificar que MySQL está corriendo
2. Verificar que el archivo `.env` está configurado
3. Activar el entorno virtual: `source venv/bin/activate`
4. Instalar dependencias: `pip install -r requirements.txt`

### Paso 2: Iniciar el servidor
```bash
python app.py
```

### Paso 3: Ejecutar las pruebas
1. Abrir `MATRIZ_PRUEBAS.md`
2. Ejecutar cada prueba según el escenario descrito
3. Marcar el estado (Pasada/Fallida) en la matriz
4. Documentar evidencia en `REGISTRO_PRUEBAS.md`

### Paso 4: Documentar resultados
1. Actualizar el resumen de ejecución
2. Agregar screenshots si hay fallos
3. Crear issue en GitHub si se detectan bugs

---

## 7. Criterios de Aceptación

| Criterio | Condición |
|----------|-----------|
| Aprobación del plan | Mínimo 90% de pruebas pasadas |
| Pruebas críticas | 100% de pruebas de seguridad deben pasar |
| Bloqueo de merge | Si falla alguna prueba crítica, no se hace merge |

### Pruebas Críticas (deben pasar al 100%)

| ID | Descripción |
|----|-------------|
| PU-27 | Seguridad: SQL Injection en /play |
| PU-38 | Seguridad: SQL Injection en /login |
| PU-01 | Petición GET a la raíz / |
| PU-06 | API de canciones funcional |

---

## 8. Responsabilidades

| Rol | Responsabilidad |
|-----|-----------------|
| Desarrollador | Ejecutar pruebas antes de PR |
| QA | Validar pruebas antes de merge |
| Líder de equipo | Aprobar merge si pruebas pasan |

---

## 9. Historial de Versiones

| Versión | Fecha | Cambios | Autor |
|---------|-------|---------|-------|
| 1.0 | 2026-02-05 | Creación del documento | Equipo F |

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Enero - Abril 2026**
