.PHONY: bootstrap dev test security package verify clean

bootstrap:
	uv sync --frozen
	uv run pre-commit install

dev:
	uvicorn app.main:app --reload --host 127.0.0.1

test:
	uv run pytest -n auto --cov=app --cov-fail-under=90 --cov-report=term-missing

security:
	uv run ruff check . --no-fix
	uv run mypy app/ --strict
	uv run bandit -r app -lll
	uv run pip-audit --strict --desc
	uv run trivy fs . --severity HIGH,CRITICAL --exit-code 1 --no-progress
	uv run gitleaks detect --no-git -v

package:
	uv build --sdist --wheel

verify: test security
	uv run python scripts/acceptance.py

clean:
	rm -rf .uv-cache dist sbom.json .coverage htmlcov .pytest_cache proof.json
	@echo "cleaned"
