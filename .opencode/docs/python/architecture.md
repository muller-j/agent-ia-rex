# Project Architecture

The application follows a layered architecture.

## Layers

### API Layer

Responsibilities:

* HTTP endpoints
* Request validation
* Response serialization

Must not contain:

* Business logic
* Database queries

### Service Layer

Responsibilities:

* Business rules
* Orchestration
* Domain workflows

### Repository Layer

Responsibilities:

* Database access
* Query construction
* Persistence

## Dependency Flow

Allowed:

API -> Service -> Repository

Forbidden:

API -> Repository

Repository -> API

## Folder Structure

```text
app/
├── api/
├── services/
├── repositories/
├── models/
├── schemas/
└── core/
```

## Principles

* Business logic belongs in services.
* Database logic belongs in repositories.
* Endpoints should stay thin.
* Services should be testable independently.
* Favor explicit dependencies.
