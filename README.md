# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall allow creating a Todo item with a title.",
      "The system shall allow adding a Todo item to the TodoList.",
      "The system shall allow removing a Todo item by index.",
      "The system shall allow listing all Todo items.",
      "The system shall allow listing only pending Todo items.",
      "The system shall allow toggling the completion status of a Todo item.",
      "The system shall provide a console menu for interacting with the user."
    ],
    "non_functional_requirements": [
      "The system shall provide a simple, console-based user interface.",
      "The system shall not persist data between sessions."
    ],
    "constraints": [
      "System is console-based (no GUI or web interface).",
      "Data is stored only in memory (no persistence).",
      "Relies on Python input/output functions for user interaction."
    ],
    "uml_entities": [
      {
        "name": "Todo",
        "attributes": [
          "title: string",
          "done: boolean"
        ],
        "methods": [
          "markDone()",
          "toggle()",
          "isDone(): boolean",
          "__str__(): string"
        ]
      },
      {
        "name": "TodoList",
        "attributes": [
          "items: List<Todo>"
        ],
        "methods": [
          "add(todo: Todo)",
          "remove(index: int)",
          "all(): List<Todo>",
          "pending(): List<Todo>"
        ]
      },
      {
        "name": "TodoUI",
        "attributes": [
          "todoList: TodoList"
        ],
        "methods": [
          "start()",
          "showMenu()",
          "addItem()",
          "listItems()",
          "toggleItem()",
          "removeItem()",
          "getString(prompt: string): string",
          "getInt(prompt: string): int"
        ]
      }
    ],
    "relationships": [
      {
        "from": "TodoList",
        "to": "Todo",
        "type": "aggregation",
        "label": "contains"
      },
      {
        "from": "TodoUI",
        "to": "TodoList",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "System Entry",
          "type": "participant"
        },
        {
          "name": "TodoUI",
          "type": "boundary"
        },
        {
          "name": "TodoList",
          "type": "control"
        },
        {
          "name": "Todo",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "System Entry",
          "to": "TodoUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "TodoUI",
          "to": "User",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "TodoUI",
          "message": "selectOption(\"Add Item\")"
        },
        {
          "order": 4,
          "from": "TodoUI",
          "to": "User",
          "message": "getString(\"Enter task title:\")"
        },
        {
          "order": 5,
          "from": "User",
          "to": "TodoUI",
          "message": "return \"Buy groceries\""
        },
        {
          "order": 6,
          "from": "TodoUI",
          "to": "Todo",
          "message": "new(title=\"Buy groceries\")"
        },
        {
          "order": 7,
          "from": "TodoUI",
          "to": "TodoList",
          "message": "add(newTodoItem)"
        },
        {
          "order": 8,
          "from": "TodoList",
          "to": "TodoUI",
          "message": "return success"
        },
        {
          "order": 9,
          "from": "TodoUI",
          "to": "User",
          "message": "displayMessage(\"Task added.\")"
        },
        {
          "order": 10,
          "from": "TodoUI",
          "to": "User",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A_USER"
        }
      ],
      "system_boundary": {
        "name": "Rule-Based Python To-Do System",
        "use_cases": [
          {
            "name": "Create Todo Item",
            "alias": "UC_CREATE"
          },
          {
            "name": "Add Todo Item to List",
            "alias": "UC_ADD"
          },
          {
            "name": "Remove Todo Item",
            "alias": "UC_REMOVE"
          },
          {
            "name": "List All Todo Items",
            "alias": "UC_LIST_ALL"
          },
          {
            "name": "List Pending Todo Items",
            "alias": "UC_LIST_PENDING"
          },
          {
            "name": "Toggle Todo Item Status",
            "alias": "UC_TOGGLE"
          }
        ]
      },
      "associations": [
        {
          "from": "A_USER",
          "to": "UC_CREATE"
        },
        {
          "from": "A_USER",
          "to": "UC_ADD"
        },
        {
          "from": "A_USER",
          "to": "UC_REMOVE"
        },
        {
          "from": "A_USER",
          "to": "UC_LIST_ALL"
        },
        {
          "from": "A_USER",
          "to": "UC_LIST_PENDING"
        },
        {
          "from": "A_USER",
          "to": "UC_TOGGLE"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-c5264580/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-c5264580/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
