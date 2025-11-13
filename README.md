# Slow Server

## Getting Started

1. Create a virtual env: `python3 -m venv .env/`
2. Go into the virtual env: `source .env/bin/activate` (or equivalent for your OS)
3. Install dependencies: `pip install flask`
4. Run: `python slow_server.py`

You now have an intentionally slow API! Use it either by:

- `GET /delay?seconds=5`
- `POST /delay`
  ```json
  { "seconds": 5 }
  ```
