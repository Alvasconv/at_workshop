# 🔬 Especificación Técnica de Tests - To-Do List Manager

## Índice
1. [Introducción](#introducción)
2. [Estructura de Tests](#estructura-de-tests)
3. [Tests BDD con Behave](#tests-bdd-con-behave)
4. [Tests Unitarios con Pytest](#tests-unitarios-con-pytest)
5. [Guía de Ejecución](#guía-de-ejecución)
6. [Interpretación de Resultados](#interpretación-de-resultados)

---

## Introducción

Este documento proporciona una especificación técnica completa de la suite de tests para la aplicación To-Do List Manager, incluyendo BDD (Behavior-Driven Development) con Behave y pruebas unitarias con Pytest.

### Objetivo
Documentar el comportamiento esperado del sistema a través de tests automatizados que sirven como especificación ejecutable.

---

## Estructura de Tests

### Organización de Directorios

```
main/
├── features/                          # Tests BDD (Behave)
│   ├── todo_list.feature             # Especificación de comportamiento
│   └── steps/
│       └── todo_list_steps.py        # Implementación de pasos
├── tests/                            # Tests unitarios (Pytest)
│   └── test_todo_list.py            # Pruebas de unidad e integración
├── todo_list.py                      # Código principal
├── behave.ini                        # Configuración de Behave
└── pytest.ini                        # Configuración de Pytest
```

### Convenciones de Nomenclatura

#### Tests BDD (Behave)
```
Scenario: [Verbo] [Objeto] [Resultado Esperado]
```
Ejemplo: `Scenario: Add a task to the to-do list`

#### Tests Unitarios (Pytest)
```
test_[clase]_[método/acción]_[resultado]
```
Ejemplo: `test_manager_add_task_success`

---

## Tests BDD con Behave

### Formato Gherkin

Los tests están escritos en **Gherkin**, un lenguaje que permite escribir tests cercanos al lenguaje natural.

### Estructura de un Escenario

```gherkin
Scenario: [Descripción]
    Given [Precondición]
    When [Acción]
    Then [Resultado Esperado]
    And [Verificación adicional]
```

### Escenarios Implementados

#### 1️⃣ **Agregar Tarea**

```gherkin
Scenario: Add a task to the to-do list
    Given the to-do list is empty
    When the user adds a task "Buy groceries"
    Then the to-do list should contain "Buy groceries"
    And the to-do list should not be empty
```

**Pasos Implementados**:
- `Given the to-do list is empty` → Verifica que la lista esté vacía
- `When the user adds a task "{title}"` → Agrega tarea a la lista
- `Then the to-do list should contain "{title}"` → Verifica que existe
- `And the to-do list should not be empty` → Confirma que no está vacía

**Código Python**:
```python
@when('the user adds a task "{title}"')
def step_user_adds_task(context, title):
    context.manager.add_task(title)

@then('the to-do list should contain "{title}"')
def step_todo_list_should_contain(context, title):
    task = context.manager.get_task_by_title(title)
    assert task is not None, f"Task '{title}' should be in the to-do list"
```

---

#### 2️⃣ **Listar Tareas**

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

**Características**:
- Usa tabla de datos para entrada
- Crea múltiples tareas
- Verifica salida con tabla

**Código Python**:
```python
@given('the to-do list contains tasks')
def step_todo_list_contains_tasks(context):
    for row in context.table:
        title = row['Title']
        priority = row.get('Priority', 'Medium')
        context.manager.add_task(title, priority=priority)

@when('the user lists all tasks')
def step_user_lists_all_tasks(context):
    context.tasks = context.manager.list_tasks()
```

---

#### 3️⃣ **Marcar como Completada**

```gherkin
Scenario: Mark a task as completed
    Given the to-do list contains tasks:
        | Title        | Status   |
        | Buy groceries | Pending  |
    When the user marks task "Buy groceries" as completed
    Then the to-do list should show task "Buy groceries" as completed
    And the task "Buy groceries" should have status "Completed"
```

**Verificaciones Múltiples**:
- Verifica que el estado cambió
- Verifica que el timestamp se registró

---

#### 4️⃣ **Limpiar Lista**

```gherkin
Scenario: Clear the entire to-do list
    Given the to-do list contains tasks:
        | Title        |
        | Buy groceries |
        | Pay bills     |
    When the user clears the to-do list
    Then the to-do list should be empty
```

**Validación**:
- Confirma lista vacía
- Reinicia contador ID

---

#### 5️⃣ **Obtener Pendientes**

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

**Verificaciones**:
- Filtra por estado correctamente
- Cuenta es exacta
- Contiene elementos esperados

---

#### 6️⃣ **Obtener por ID**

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

**Validaciones**:
- Búsqueda por ID funciona
- Atributos son correctos

---

## Tests Unitarios con Pytest

### Estructura de Tests

```python
class TestNombreClase:
    """Agrupa tests relacionados."""
    
    @pytest.fixture
    def fixture_name(self):
        """Crea recursos reutilizables."""
        return resource
    
    def test_descripcion(self, fixture_name):
        """Test individual."""
        # Arrange
        # Act
        # Assert
```

### Tests de la Clase Task

#### Test: Creación de Tarea

```python
def test_task_creation(self):
    """Test task creation with all required attributes."""
    task = Task(1, "Buy groceries", "Buy milk and bread", "High")
    
    assert task.task_id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Buy milk and bread"
    assert task.priority == "High"
    assert task.status == "Pending"
    assert task.created_at is not None
    assert task.completed_at is None
```

**Validaciones**:
- ID asignado correctamente
- Todos los atributos establecidos
- Timestamps inicializados

---

#### Test: Marcar Completada

```python
def test_mark_task_completed(self):
    """Test marking a task as completed."""
    task = Task(1, "Test task")
    
    assert task.status == "Pending"
    assert task.completed_at is None
    
    task.mark_completed()
    
    assert task.status == "Completed"
    assert task.completed_at is not None
```

**Transición de Estado**:
- Pending → Completed
- Timestamp se registra

---

#### Test: Representación String

```python
def test_task_string_representation(self):
    """Test string representation of a task."""
    task = Task(1, "Buy groceries", "", "High")
    task_str = str(task)
    
    assert "Buy groceries" in task_str
    assert "High" in task_str
    assert "Pending" in task_str
    assert "○" in task_str  # Pending indicator
    
    task.mark_completed()
    task_str = str(task)
    assert "✓" in task_str  # Completed indicator
```

**Características Visuales**:
- Indicadores: ○ (Pending), ✓ (Completed)
- Incluye todos los atributos

---

### Tests de TodoListManager

#### Test: Inicialización

```python
def test_manager_initialization(self, manager):
    """Test manager initialization."""
    assert manager.tasks == []
    assert manager.next_id == 1
    assert manager.is_empty()
```

---

#### Test: Agregar Múltiples Tareas

```python
def test_add_multiple_tasks(self, manager):
    """Test adding multiple tasks."""
    task1 = manager.add_task("Task 1", "Desc 1", "High")
    task2 = manager.add_task("Task 2", "Desc 2", "Low")
    task3 = manager.add_task("Task 3", "Desc 3", "Medium")
    
    assert len(manager.tasks) == 3
    assert task1.task_id == 1
    assert task2.task_id == 2
    assert task3.task_id == 3
    assert manager.next_id == 4
```

**Validaciones**:
- Cantidad correcta de tareas
- IDs asignados secuencialmente
- Próximo ID correcto

---

#### Test: Búsqueda Case-Insensitive

```python
def test_get_task_by_title_case_insensitive(self, manager):
    """Test that title search is case-insensitive."""
    manager.add_task("Buy Groceries")
    
    task = manager.get_task_by_title("buy groceries")
    assert task is not None
    assert task.title == "Buy Groceries"
```

---

#### Test: Flujo Complejo

```python
def test_complex_workflow(self, manager):
    """Test a complex workflow with multiple operations."""
    # Add initial tasks
    manager.add_task("Buy groceries", "Milk, bread, cheese", "High")
    manager.add_task("Pay bills", "Electric and water", "High")
    manager.add_task("Clean house", "", "Low")
    
    # Verify count
    assert len(manager.list_tasks()) == 3
    
    # Mark some as completed
    manager.mark_task_completed("Buy groceries")
    manager.mark_task_completed("Pay bills")
    
    # Check counts
    assert len(manager.get_completed_tasks()) == 2
    assert len(manager.get_pending_tasks()) == 1
    
    # Add another task
    manager.add_task("Go to gym", "45 minutes", "Medium")
    
    # Final check
    assert len(manager.list_tasks()) == 4
    assert len(manager.get_pending_tasks()) == 2
```

---

### Tests de Integración

#### Test: Flujo Completo de Usuario

```python
def test_full_user_workflow(self):
    """Test a complete user workflow."""
    manager = TodoListManager()
    
    # Start with empty list
    assert manager.is_empty()
    
    # Add tasks
    manager.add_task("Prepare presentation", "For Friday meeting", "High")
    manager.add_task("Review code", "Pull request #123", "High")
    manager.add_task("Update documentation", "API docs", "Medium")
    manager.add_task("Plan vacation", "", "Low")
    
    # Verify all tasks added
    assert len(manager.list_tasks()) == 4
    assert not manager.is_empty()
    
    # Complete some tasks
    assert manager.mark_task_completed("Prepare presentation")
    assert manager.mark_task_completed("Review code")
    
    # Check completion
    assert len(manager.get_completed_tasks()) == 2
    assert len(manager.get_pending_tasks()) == 2
    
    # Clear all
    manager.clear_all_tasks()
    assert manager.is_empty()
    assert len(manager.list_tasks()) == 0
```

---

## Guía de Ejecución

### Ejecutar Tests Behave

#### Todos los tests
```bash
cd /workspaces/at_workshop/main
behave features/
```

#### Con salida verbose
```bash
behave features/ -v
```

#### Generar reporte JSON
```bash
behave features/ --format=json --outfile=reports/test_results.json
```

#### Ejecutar escenario específico
```bash
behave features/todo_list.feature:9
```

---

### Ejecutar Tests Pytest

#### Todos los tests
```bash
cd /workspaces/at_workshop/main
pytest tests/
```

#### Con salida verbose
```bash
pytest tests/ -v
```

#### Test específico
```bash
pytest tests/test_todo_list.py::TestTask::test_task_creation -v
```

#### Con cobertura
```bash
pytest tests/ --cov=todo_list --cov-report=html
```

---

### Ejecutar Todos los Tests

```bash
# Ejecutar ambas suites
behave features/ && pytest tests/ -v
```

---

## Interpretación de Resultados

### Salida Behave Exitosa

```
1 feature passed, 0 failed, 0 skipped
6 scenarios passed, 0 failed, 0 skipped
29 steps passed, 0 failed, 0 skipped, 0 undefined
Took 0m0.004s
```

**Significado**:
- ✅ 1 característica completada
- ✅ 6 escenarios pasados
- ✅ 29 pasos ejecutados correctamente

### Salida Pytest Exitosa

```
tests/test_todo_list.py::TestTask::test_task_creation PASSED         [  5%]
tests/test_todo_list.py::TestTask::test_task_with_default_values PASSED [ 10%]
...
============================== 20 passed in 0.03s ==========================
```

**Significado**:
- ✅ Todos los 20 tests pasaron
- ✅ Tiempo de ejecución muy rápido (0.03s)

### Errores Comunes

#### Error: Step Ambiguo
```
AmbiguousStep: has already been defined
```
**Solución**: Revisar que no existan pasos con patrones similares en `todo_list_steps.py`

#### Error: Step No Encontrado
```
UndefinedStep: No matching step definition
```
**Solución**: Implementar el paso en `features/steps/todo_list_steps.py`

---

## Conclusión

Esta especificación técnica proporciona una referencia completa para:
- Entender cómo funcionan los tests
- Agregar nuevos tests
- Interpretar resultados de ejecución
- Debuguear fallos

**Documentación sincronizada con código en tiempo real.**
