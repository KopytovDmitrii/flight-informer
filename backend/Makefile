# Flight Informer Backend Makefile

# Default target
.PHONY: help
help:
	@echo "Flight Informer Backend"
	@echo "======================"
	@echo "Available commands:"
	@echo "  setup     - Install all dependencies"
	@echo "  run       - Start all backend services"
	@echo "  install   - Install dependencies (alias for setup)"
	@echo "  start     - Start services (alias for run)"
	@echo "  help      - Show this help message"

.PHONY: setup install
setup install:
	@echo "Installing dependencies..."
	pip install -r api-gateway/requirements.txt
	pip install -r auth-service/requirements.txt
	pip install -r chat-service/requirements.txt
	pip install -r schedule-service/requirements.txt
	pip install -r llm-service/requirements.txt
	@echo "Dependencies installed successfully!"

.PHONY: run start
run start:
	@echo "Starting backend services..."
	powershell -ExecutionPolicy Bypass -File start-services.ps1