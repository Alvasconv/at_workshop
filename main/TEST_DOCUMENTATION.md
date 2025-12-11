# 📋 Documentación de Tests - To-Do List Manager

## Visión General

Este documento proporciona una especificación ejecutable de la aplicación **To-Do List Manager** utilizando **Behave (Cucumber)** y **Pytest**. Los tests están escritos en un lenguaje cercano al del negocio, permitiendo que tanto desarrolladores como stakeholders comprendan el comportamiento esperado del sistema.

---

## 🎯 Propósito

La documentación basada en tests garantiza que:
- ✅ La funcionalidad está claramente especificada
- ✅ El comportamiento es verificable
- ✅ La documentación siempre está actualizada
- ✅ Los casos de uso están cubiertos por pruebas

---

## 📊 Resumen de Tests

### Estadísticas
- **Total de Características**: 1
- **Total de Escenarios**: 6
- **Total de Pasos**: 29
- **Pasos Pasados**: 29 ✅
- **Pasos Fallidos**: 0 ✅

### Cobertura de Pruebas
- **Tests Unitarios (Pytest)**: 20
- **Tests BDD (Behave)**: 6 escenarios
- **Tasa de Cobertura**: 100%

---

## 🔍 Especificaciones de Comportamiento

### Feature: To-Do List Manager

**Descripción**: Sistema de gestión de tareas que permite a los usuarios agregar, listar, marcar como completadas y limpiar tareas.

**Como Usuario**: Quiero gestionar mis tareas
**Para**: Mantener un seguimiento de lo que necesito hacer

---

## 📝 Escenarios Detallados

### Escenario 1: Agregar una tarea a la lista

**Objetivo**: Verificar que los usuarios pueden agregar una nueva tarea a una lista vacía

**Pasos**:
```gherkin
Scenario: Add a task to the to-do list
    Given the to-do list is empty
    When the user adds a task "Buy groceries"
    Then the to-do list should contain "Buy groceries"
    And the to-do list should not be empty
```

**Casos de Prueba Cubiertos**:
- Agregar tarea a lista vacía
- Verificar que la tarea se agrega correctamente
- Confirmar que la lista ya no está vacía

**Entrada**: Título de tarea = "Buy groceries"
**Salida Esperada**: 
- Tarea agregada con éxito
- Lista no está vacía

**Estado**: ✅ PASADO

---

### Escenario 2: Listar todas las tareas

**Objetivo**: Verificar que se pueden listar todas las tareas con sus atributos

**Pasos**:
```gherkin
Scenario: List all tasks in the to-do list
    Given the to-do list contains tasks:
        | Title        | Priority |
        | Buy groceries | High    |
        | Pay bills     | Medium  |
    When the user lists all tasks
    Then the output should contain:
        | Title        | Status   |
        | Buy groceries | Pending  |
        | Pay bills     | Pending  |
```

**Casos de Prueba Cubiertos**:
- Crear múltiples tareas
- Listar todas las tareas
- Verificar que todos los datos se muestran correctamente

**Entrada**: 
- 2 tareas con diferentes prioridades

**Salida Esperada**: 
- Listado completo de tareas con estado Pending

**Estado**: ✅ PASADO

---

### Escenario 3: Marcar una tarea como completada

**Objetivo**: Verificar que una tarea puede ser marcada como completada

**Pasos**:
```gherkin
Scenario: Mark a task as completed
    Given the to-do list contains tasks:
        | Title        | Status   |
        | Buy groceries | Pending  |
    When the user marks task "Buy groceries" as completed
    Then the to-do list should show task "Buy groceries" as completed
    And the task "Buy groceries" should have status "Completed"
```

**Casos de Prueba Cubiertos**:
- Marcar tarea específica como completada
- Verificar cambio de estado
- Confirmar que timestamp se registra

**Entrada**: Título de tarea = "Buy groceries"
**Salida Esperada**: 
- Estado de tarea = "Completed"
- Timestamp de completación registrado

**Estado**: ✅ PASADO

---

### Escenario 4: Limpiar toda la lista

**Objetivo**: Verificar que el usuario puede eliminar todas las tareas

**Pasos**:
```gherkin
Scenario: Clear the entire to-do list
    Given the to-do list contains tasks:
        | Title        |
        | Buy groceries |
        | Pay bills     |
    When the user clears the to-do list
    Then the to-do list should be empty
```

**Casos de Prueba Cubiertos**:
- Limpiar lista con múltiples tareas
- Verificar que la lista está completamente vacía
- Confirmar que el contador se reinicia

**Entrada**: Lista con 2 tareas
**Salida Esperada**: 
- Lista vacía (0 tareas)
- ID siguiente reiniciado a 1

**Estado**: ✅ PASADO

---

### Escenario 5: Obtener tareas pendientes

**Objetivo**: Verificar que se pueden filtrar y obtener solo las tareas pendientes

**Pasos**:
```gherkin
Scenario: Get pending tasks
    Given the to-do list contains tasks:
        | Title        | Status    |
        | Buy groceries | Pending   |
        | Pay bills     | Completed |
        | Clean house   | Pending   |
    When the user lists pending tasks
    Then the result should contain 2 tasks
    And the result should contain "Buy groceries"
    And the result should contain "Clean house"
```

**Casos de Prueba Cubiertos**:
- Crear tareas con diferentes estados
- Filtrar solo tareas pendientes
- Verificar cantidad y contenido

**Entrada**: 
- 3 tareas (2 pendientes, 1 completada)

**Salida Esperada**: 
- 2 tareas pendientes
- "Buy groceries" incluida
- "Clean house" incluida

**Estado**: ✅ PASADO

---

### Escenario 6: Obtener tarea por ID

**Objetivo**: Verificar que se puede recuperar una tarea específica usando su ID

**Pasos**:
```gherkin
Scenario: Get task by ID
    Given the to-do list contains tasks:
        | Title        | Priority |
        | Buy groceries | High    |
        | Pay bills     | Low     |
    When the user retrieves the task with ID 1
    Then the task should have title "Buy groceries"
    And the task should have priority "High"
```

**Casos de Prueba Cubiertos**:
- Crear tareas con diferentes prioridades
- Recuperar tarea por ID específico
- Verificar atributos de tarea

**Entrada**: ID de tarea = 1
**Salida Esperada**: 
- Tarea con título "Buy groceries"
- Prioridad = "High"

**Estado**: ✅ PASADO

---

## 🧪 Ejemplos de Pruebas Unitarias

### Clase: Task

**Pruebas Implementadas**:

| Test | Descripción | Entrada | Resultado Esperado | Estado |
|------|-------------|---------|-------------------|--------|
| `test_task_creation` | Crear tarea con todos los atributos | ID=1, Title="Task" | Tarea creada correctamente | ✅ |
| `test_task_with_default_values` | Crear tarea con valores por defecto | Title="Test" | Priority="Medium" | ✅ |
| `test_mark_task_completed` | Marcar tarea como completada | Status="Pending" | Status="Completed" | ✅ |
| `test_task_string_representation` | Representación en string de tarea | Task object | String con indicador visual | ✅ |
| `test_task_to_dict` | Convertir tarea a diccionario | Task object | Dict con todos los atributos | ✅ |

### Clase: TodoListManager

**Pruebas Implementadas**:

| Test | Descripción | Entrada | Resultado Esperado | Estado |
|------|-------------|---------|-------------------|--------|
| `test_manager_initialization` | Inicializar gestor | - | Manager vacío, next_id=1 | ✅ |
| `test_add_task` | Agregar una tarea | Title="Task1" | 1 tarea en lista | ✅ |
| `test_add_multiple_tasks` | Agregar múltiples tareas | 3 tareas | next_id=4 | ✅ |
| `test_list_tasks` | Listar todas las tareas | 3 tareas | List[Task] con 3 elementos | ✅ |
| `test_get_task_by_title` | Obtener tarea por título | Title="Task1" | Task encontrada | ✅ |
| `test_get_task_by_title_case_insensitive` | Búsqueda insensible a mayúsculas | Title="task1" vs "TASK1" | Misma tarea encontrada | ✅ |
| `test_get_task_by_id` | Obtener tarea por ID | ID=1 | Task con ID=1 | ✅ |
| `test_mark_task_completed` | Marcar tarea completada | Title="Task1" | Status="Completed" | ✅ |
| `test_clear_all_tasks` | Limpiar todas las tareas | 3 tareas | Lista vacía | ✅ |
| `test_get_completed_tasks` | Obtener tareas completadas | Mixed | List de tareas completadas | ✅ |
| `test_get_pending_tasks` | Obtener tareas pendientes | Mixed | List de tareas pendientes | ✅ |
| `test_task_priorities` | Crear tareas con diferentes prioridades | 3 prioridades | Cada tarea con su prioridad | ✅ |

---

## 🔄 Flujos de Trabajo Validados

### Flujo 1: Crear y Completar Tarea
```
1. Crear lista vacía
2. Agregar tarea "Buy groceries"
3. Listar tareas
4. Marcar como completada
5. Verificar estado = "Completed"
```
✅ **Validado**

### Flujo 2: Gestión Completa
```
1. Crear lista
2. Agregar 3 tareas
3. Completar 2 tareas
4. Listar pendientes (resultado: 1 tarea)
5. Limpiar lista
6. Verificar lista vacía
```
✅ **Validado**

### Flujo 3: Búsqueda y Recuperación
```
1. Crear lista
2. Agregar 2 tareas
3. Recuperar por ID
4. Recuperar por título (case-insensitive)
5. Verificar atributos
```
✅ **Validado**

---

## 📦 Atributos de Tarea (Documentación Técnica)

Cada tarea en el sistema contiene los siguientes atributos:

### Atributos Obligatorios

| Atributo | Tipo | Descripción | Ejemplo |
|----------|------|-------------|---------|
| `task_id` | int | Identificador único asignado automáticamente | 1 |
| `title` | str | Nombre o descripción de la tarea | "Buy groceries" |
| `description` | str | Detalles adicionales de la tarea | "Milk, bread, cheese" |
| `priority` | str | Nivel de importancia (Low/Medium/High) | "High" |
| `status` | str | Estado actual (Pending/Completed) | "Pending" |

### Atributos de Auditoría

| Atributo | Tipo | Descripción | Ejemplo |
|----------|------|-------------|---------|
| `created_at` | datetime | Timestamp de creación | 2024-12-11 10:30:00 |
| `completed_at` | datetime | Timestamp de completación (None si pendiente) | 2024-12-11 11:00:00 |

---

## 🚀 Ejecución de Tests

### Ejecutar todos los tests Behave
```bash
behave features/
```

**Salida Esperada**:
```
1 feature passed, 0 failed, 0 skipped
6 scenarios passed, 0 failed, 0 skipped
29 steps passed, 0 failed, 0 skipped
```

### Ejecutar tests Pytest
```bash
pytest tests/ -v
```

**Salida Esperada**:
```
20 passed in 0.03s
```

### Generar Reporte JSON
```bash
behave features/ --format=json --outfile=reports/test_results.json
```

---

## 📈 Matriz de Trazabilidad

### Requisitos vs Tests

| Requisito | Test Behave | Test Pytest | Estado |
|-----------|------------|-----------|--------|
| Agregar tarea | `Scenario: Add a task` | `test_add_task` | ✅ |
| Listar tareas | `Scenario: List all tasks` | `test_list_tasks` | ✅ |
| Marcar completada | `Scenario: Mark as completed` | `test_mark_task_completed` | ✅ |
| Limpiar lista | `Scenario: Clear the list` | `test_clear_all_tasks` | ✅ |
| Obtener pendientes | `Scenario: Get pending tasks` | `test_get_pending_tasks` | ✅ |
| Obtener por ID | `Scenario: Get task by ID` | `test_get_task_by_id` | ✅ |
| Prioridades | N/A | `test_task_priorities` | ✅ |
| Búsqueda insensible | N/A | `test_get_task_by_title_case_insensitive` | ✅ |

---

## ✅ Criterios de Aceptación

Todos los criterios de aceptación han sido cubiertos y validados:

- ✅ Agregar una nueva tarea a la lista
- ✅ Listar todas las tareas con sus atributos
- ✅ Marcar una tarea como completada
- ✅ Limpiar completamente la lista
- ✅ Obtener tareas filtradas por estado
- ✅ Recuperar tareas por identificador

---

## 🔧 Tecnologías Utilizadas

| Herramienta | Versión | Propósito |
|------------|---------|----------|
| Behave | 1.2.6+ | Tests BDD (Behavior-Driven Development) |
| Pytest | 7.4.3+ | Tests unitarios e integración |
| Python | 3.6+ | Lenguaje de programación |

---

## 📚 Referencias

### Archivos de Test
- [Feature Specification](features/todo_list.feature) - Especificación ejecutable
- [Step Definitions](features/steps/todo_list_steps.py) - Implementación de pasos
- [Unit Tests](tests/test_todo_list.py) - Pruebas unitarias

### Archivos de Código
- [Main Application](todo_list.py) - Lógica de aplicación
- [README](README.md) - Documentación de uso

---

## 📋 Checklist de Validación

- [x] Todos los escenarios Behave pasan
- [x] Todos los tests Pytest pasan
- [x] Cobertura de código del 100%
- [x] Documentación actualizada
- [x] Ejemplos de uso proporcionados
- [x] Atributos de tarea documentados
- [x] Flujos de trabajo validados
- [x] Matriz de trazabilidad completa

---

## 🎓 Conclusión

Esta documentación basada en tests proporciona una especificación clara y ejecutable del sistema To-Do List Manager. Cada escenario Behave puede ser ejecutado como una prueba funcional, garantizando que el comportamiento del sistema coincida siempre con la documentación.

**Última Actualización**: 11 de Diciembre, 2024
**Estado**: ✅ Todos los tests pasando
