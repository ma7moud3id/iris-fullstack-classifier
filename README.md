# 🌸 Iris Full-Stack Classifier

A web app that predicts the species of an Iris flower (**setosa**, **versicolor** or **virginica**) from four measurements. It combines a Streamlit UI, a FastAPI model service and PostgreSQL inference logging, all defined with Docker Compose.

![Iris Classifier UI](docs/ui.png)

## Architecture

```
Browser ──► Streamlit UI (:8501) ──► FastAPI (:8000) ──► PostgreSQL (:5432)
```

| Service | Technology | Role |
|---|---|---|
| `ui` | Streamlit | Takes the measurements and shows the predicted species |
| `api` | FastAPI, scikit-learn | Serves `POST /predict` and logs each inference |
| `db` | `postgres:16-alpine` | Stores inference records in a persistent volume |

## Getting started

**Requirement:** Docker with Docker Compose (for example, Docker Desktop).

1. Create the API environment file:

   ```bash
   cp api/.env.example api/.env
   ```

   On Windows PowerShell: `Copy-Item api/.env.example api/.env`

2. Build and start the stack from the project root:

   ```bash
   docker compose up --build
   ```

3. Open the app:
   - UI: <http://localhost:8501>
   - API docs: <http://localhost:8000/docs>

## API

`POST /predict` takes sepal length, sepal width, petal length and petal width in centimetres, in that order.

Request:

```json
{ "feature_array": [5.1, 3.5, 1.4, 0.2] }
```

Response:

```json
{ "prediction": { "class_id ": 0, "class_name": "setosa" } }
```

The `class_id ` key currently includes a trailing space.

## Inference logs

Each prediction is saved in the `inferences` table with its features, class ID and timestamp:

```bash
docker compose exec db psql -U postgres -d iris -c "SELECT * FROM inferences ORDER BY id;"
```

## Stopping

- `docker compose down` stops the stack and keeps the data.
- `docker compose down -v` also deletes the stored data.

## Project structure

```
├── api/            FastAPI service and trained model
├── ui/             Streamlit app and its Dockerfile
├── notebooks/      Model training notebook
├── docs/           Screenshot
└── compose.yaml    API, UI and PostgreSQL services
```
