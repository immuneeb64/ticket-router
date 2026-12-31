# Ticket Router

A small FastAPI service that classifies customer support ticket messages into a route using case-insensitive keyword rules.

## What it does

- Accepts a support ticket message via `POST /route`.
- Validates that `message` is a string between **1 and 2000 characters** (empty or invalid requests return HTTP `422`).
- Scans the lowercased message against `RULES` in order and returns the **first** matching route along with the matched keyword as the `reason`.
- Returns `"other"` with `"no rule matched"` if no rule matches.

## Routing rules

| Route | Keywords |
| --- | --- |
| `refunds` | `refund`, `money back` |
| `cards` | `card`, `lost card`, `blocked card`, `new card` |
| `cash` | `cash`, `cash machines`, `taking out cash` |
| `payments` | `payment`, `paying in shops`, `bills`, `charges` |
| `transfers` | `transfers`, `sending money`, `money` |
| `account` | `logging in`, `personal details`, `account` |
| `other` | Fallback when no keyword matches |

## API usage

**Endpoint:** `POST /route`

**Request:**

```json
{
  "message": "Where is my refund?"
}
```

**Response (`200 OK`):**

```json
{
  "route": "refunds",
  "reason": "found 'refund'"
}
```

## Run the development server

Run the development server from this directory:

```powershell
uv run fastapi dev main.py --app app --reload-dir .
```

Specifying `--app app` makes FastAPI use the `app = FastAPI()` object in
`main.py` even if automatic app discovery is unavailable.

Once running, open `http://127.0.0.1:8000/docs` to test the endpoint interactively.

## Run tests

```powershell
uv run pytest
```
