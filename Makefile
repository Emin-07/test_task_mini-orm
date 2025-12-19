.PHONY: requirements venv setup install clean run

# Синхронизация uv зависимостей в requirements.txt 
requirements: 
	uv pip compile pyproject.toml -o requirements.txt
	@echo "Production requireme nts generated"

# Создание виртуальных зависимостей
venv:
	@echo "Creating virtual environment..."
	python3 -m venv .venv
	@echo "Virtual environment created at .venv/"
	@echo "Activate with: source .venv/bin/activate"

# Setup: create venv and install dependencies
setup: venv
	@echo "Installing dependencies..."
	. .venv/bin/activate && pip install --upgrade pip
	. .venv/bin/activate && pip install -r requirements.txt
	@echo "Setup complete!"
	@echo "Activate with: source .venv/bin/activate"

install:
	. .venv/bin/activate && pip install -r requirements.txt

run:
	@echo "Starting application..."
	. .venv/bin/activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000

clean:
	@echo "Cleaning up... 🧹"
	rm -rf .venv
	rm -rf __pycache__
	rm -rf *.pyc
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@echo "Clean complete!"

help:
	@echo "Available commands:"
	@echo "  make venv     - Create virtual environment"
	@echo "  make setup    - Create venv and install dependencies"
	@echo "  make install  - Install dependencies (requires active venv)"
	@echo "  make run      - Run the application"
	@echo "  make clean    - Remove virtual environment and cache"
	@echo "  make help     - Show this help message"