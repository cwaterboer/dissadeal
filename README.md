# Dissadeal

Production-ready Django architecture for a multi-tenant SaaS platform.

## Architecture Summary

- Framework: Django + Django REST Framework
- Multi-tenancy model: organization-scoped data (row-level isolation)
- Database: PostgreSQL
- Async jobs: Celery + Redis
- API docs: drf-spectacular
- Test runner: pytest + pytest-django

## Folder Structure

```text
dissadeal/
	pyproject.toml
	.env.example
	Makefile
	manage.py

	config/
		__init__.py
		asgi.py
		wsgi.py
		urls.py
		celery.py
		settings/
			__init__.py
			base.py
			dev.py
			prod.py
			test.py
		logging/
			__init__.py
			formatters.py
			filters.py
			handlers.py

	common/
		__init__.py
		apps.py
		constants.py
		exceptions.py
		typing.py
		middleware/
			request_id.py
			tenant_context.py
			audit_context.py
		models/
			base.py
			mixins.py
			soft_delete.py
		db/
			routers.py
			managers.py
			queryset.py
		utils/
			datetime.py
			crypto.py
			validators.py
			idempotency.py
		api/
			pagination.py
			permissions.py
			renderers.py

	accounts/
	organizations/
	integrations/
	crm_sync/
	campaigns/
	automation/
	communications/
	scheduling/
	ai/
	billing/
	analytics/

	tests/
		conftest.py
		smoke/
			test_project_smoke.py
```

## Domain App Responsibilities

- accounts: user auth, user profile, role foundations
- organizations: tenant root entity, memberships, tenant settings, current tenant middleware
- integrations: provider configurations, OAuth tokens, webhook event persistence
- crm_sync: sync job lifecycle, cursors, and sync error tracking
- campaigns: campaigns, audiences, and campaign templates
- automation: workflows, rules, and workflow run state
- communications: outbound messages and delivery events
- scheduling: schedules, bookings, and reminders
- ai: prompt templates, AI jobs, and AI outputs
- billing: customers, subscriptions, invoices, and payments
- analytics: event ingestion and daily aggregate snapshots
- common: shared middleware, base models, API primitives, utilities, and exceptions

## Settings Architecture

- config.settings.base: canonical defaults for apps, middleware, DB, Celery, cache, logging, DRF
- config.settings.dev: local developer overrides (DEBUG, CORS open, console email)
- config.settings.prod: security-hardening overrides for production
- config.settings.test: deterministic and fast test settings

Set environment via:

```bash
export DJANGO_SETTINGS_MODULE=config.settings.dev
```

Other key variables are in [.env.example](.env.example).

## Installed Apps Breakdown

Django core:

- django.contrib.admin
- django.contrib.auth
- django.contrib.contenttypes
- django.contrib.sessions
- django.contrib.messages
- django.contrib.staticfiles

Third-party:

- corsheaders
- rest_framework
- django_filters
- drf_spectacular
- django_celery_beat
- django_celery_results
- health_check

Project apps:

- common
- accounts
- organizations
- integrations
- crm_sync
- campaigns
- automation
- communications
- scheduling
- ai
- billing
- analytics

## Middleware Structure

Current middleware order in base settings:

1. Security/session/CORS/common middleware stack
2. CSRF + auth + messages + clickjacking
3. common.middleware.request_id.RequestIDMiddleware
4. organizations.middleware.CurrentOrganizationMiddleware
5. common.middleware.audit_context.AuditContextMiddleware

This gives request correlation IDs and tenant context early for logs and services.

## Logging

Structured JSON logging is configured in [config/settings/base.py](config/settings/base.py) and implemented in [config/logging/formatters.py](config/logging/formatters.py).

Log payload fields include:

- timestamp
- level
- logger
- message
- request_id
- org_id
- user_id
- task_id

## Celery + Redis

Celery is configured in [config/celery.py](config/celery.py) and settings define:

- broker URL from REDIS_URL
- result backend from CELERY_RESULT_BACKEND
- task queues by route:
	- io_bound for integration/communication tasks
	- cpu_bound for analytics/AI tasks

## Conventions

Project conventions:

- Keep business logic in domain services/selectors, not views
- Treat models as persistence entities with light invariants only
- Keep tenant-aware models organization-scoped by default
- Make external/webhook workflows idempotent
- Use UTC everywhere

Naming conventions:

- apps: snake_case plural
- model classes: PascalCase singular
- service modules: service-oriented verbs and bounded context nouns
- task names: app.action_subject pattern
- endpoints: /api/v1/... (versioned API namespace)

## Dependency Management

Poetry is used as the dependency manager.

Install all runtime + dev + test dependencies:

```bash
poetry install --with dev,test
```

Rationale:

- lockfile-driven reproducibility
- dependency grouping (runtime/dev/test)
- consistent CI and local workflows

## Recommended Third-Party Libraries

Already included:

- Django
- djangorestframework
- django-filter
- drf-spectacular
- psycopg[binary]
- celery
- redis
- django-celery-beat
- django-celery-results
- django-environ
- structlog
- sentry-sdk
- django-health-check
- httpx

Recommended next additions based on roadmap:

- djangorestframework-simplejwt (JWT auth)
- django-axes (brute-force protection)
- django-storages + boto3 (object storage)

## Testing Setup

Pytest configuration is in [pyproject.toml](pyproject.toml) under [tool.pytest.ini_options].

Test settings:

- DJANGO_SETTINGS_MODULE=config.settings.test
- MD5 password hasher for speed
- in-memory email backend
- Celery eager mode (no broker required in unit tests)
- local-memory cache backend

Smoke tests are in [tests/smoke/test_project_smoke.py](tests/smoke/test_project_smoke.py):

- health endpoint returns 200
- admin login page returns 200
- OpenAPI schema endpoint returns 200

Run tests:

```bash
poetry run pytest
```

Or via Make:

```bash
make test
```

## Troubleshooting Expected Test Errors

A. poetry: command not found

- Symptom: shell returns `poetry: command not found`
- Install Poetry first:
	- Linux/macOS: `pipx install poetry`
	- Verify: `poetry --version`
- Then install project deps: `poetry install --with dev,test`

B. No module named pytest

- Symptom: `python -m pytest` fails with missing module
- Install test dependencies:
	- Preferred: `poetry install --with dev,test`
	- Fallback: `python -m pip install pytest pytest-django pytest-cov`
- Re-run: `python -m pytest tests/smoke -q`

1. Module import errors (example: missing middleware or model)

- Symptom: ModuleNotFoundError during pytest startup
- Check stack trace import path against settings references in [config/settings/base.py](config/settings/base.py)
- Fix by creating the missing module or correcting import path

2. ImproperlyConfigured: Requested setting but settings are not configured

- Symptom: tests fail before collection
- Ensure DJANGO_SETTINGS_MODULE is set to config.settings.test
- Confirm [tests/conftest.py](tests/conftest.py) exists and pyproject pytest config is present

3. Database connection failures in tests

- Symptom: OperationalError for PostgreSQL
- Confirm DATABASE_URL is reachable for test environment
- If local DB is unavailable, start PostgreSQL and ensure credentials match .env

4. Redis/Celery dependency errors while testing

- Symptom: broker connection attempts during tests
- Ensure config.settings.test keeps:
	- CELERY_TASK_ALWAYS_EAGER = True
	- CELERY_TASK_EAGER_PROPAGATES = True
- Unit tests should not require running Redis broker

5. URL/endpoint smoke test failures

- Symptom: 404 on /health/ or /api/schema/
- Verify URL patterns in [config/urls.py](config/urls.py)
- Ensure the corresponding third-party apps are in INSTALLED_APPS

6. AUTH_USER_MODEL errors

- Symptom: model lookup failures mentioning accounts.User
- Ensure [accounts/models/user.py](accounts/models/user.py) exists and migrations are created/applied

## Quick Verification Commands

```bash
# Syntax check
python -m compileall config common accounts organizations integrations crm_sync campaigns automation communications scheduling ai billing analytics

# Migrations sanity
poetry run python manage.py makemigrations --check

# Full test run
poetry run pytest -q
```
