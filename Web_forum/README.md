1. Instaliranje package managera uv
	C:\> winget install --id=astral-sh.uv  -e
2.	Inicijaliziranje okruženja (pokrenuti u glavnom folderu – „forum_app“),
	C:\> uv init
3.	Dodati ovisnosti (dependency) u datoteku pyproject.toml:
	dependencies = [
		"fastapi",
		"jinja2",
		"sqlalchemy",
		"uvicorn",
		"python-multipart"
	]
4.	Instalirati sve potrebne package:
	C:\> uv sync
5.	Pokrenuti aplikaciju:
	C:\> uv run main.py
6.	Otvorite preglednik na http://127.0.0.1:8000