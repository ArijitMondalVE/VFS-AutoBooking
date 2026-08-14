.PHONY: help up down restart logs backend-shell frontend-shell

help:
	@echo "Available commands:"
	@echo "  make up               - Start all services"
	@echo "  make down             - Stop all services"
	@echo "  make restart          - Restart all services"
	@echo "  make logs             - View logs from all services"
	@echo "  make backend-shell    - Enter the backend container shell"
	@echo "  make frontend-shell   - Enter the frontend container shell"

up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

backend-shell:
	docker-compose exec backend /bin/bash

frontend-shell:
	docker-compose exec frontend /bin/sh
