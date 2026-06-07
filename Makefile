.PHONY: install test lint run clean

install:
	cd backend && pip install -r requirements.txt
	cd frontend && npm install

test:
	cd backend && pytest tests/
	cd frontend && npm test

lint:
	cd backend && pip install ruff && ruff check .
	cd frontend && npm run lint

run:
	docker-compose up

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf frontend/node_modules
	rm -rf backend/venv
