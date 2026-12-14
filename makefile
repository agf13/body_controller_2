

run:
	python -B main.py

rm_cache:
	find . -type d -name '__pycache*' -not -path "*/.venv*" -exec rm -rf {} +
