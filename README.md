# Ticket Router

Run the development server from this directory:

```powershell
uv run fastapi dev main.py --app app --reload-dir .
```

Specifying `--app app` makes FastAPI use the `app = FastAPI()` object in
`main.py` even if automatic app discovery is unavailable.