<<<<<<< HEAD
# Python Flask Application - Azure DevOps CI/CD

A small Flask web application with automated tests and an Azure Pipelines
Build -> Test -> Deploy workflow targeting Azure App Service on Linux.

## Project contents

- `app.py`: Flask application with `/`, `/health`, and `/api/info`.
- `requirements.txt`: Production dependencies (Flask and Gunicorn).
- `requirements-dev.txt`: Test dependencies (Pytest).
- `tests/test_app.py`: Three automated tests.
- `azure-pipelines.yml`: Azure DevOps multi-stage pipeline.
- `docs/deployment-guide.md`: Start-to-end setup and deployment instructions.

## Run locally (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
python app.py
```

Open http://127.0.0.1:5000

Run tests in another terminal (with the virtual environment activated):

```powershell
pytest -v
```

## Run locally (Linux/macOS)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
python app.py
```

In another terminal:

```bash
pytest -v
```

## Azure DevOps setup

1. Create an Azure DevOps project and an Azure Repos Git repository.
2. Create an Azure Resource Manager service connection named
   `sc-azure-flask-devops` (or update the YAML variable).
3. Give its identity permission to deploy to the target App Service/resource group.
4. Edit `azure-pipelines.yml`:
   - Set `azureServiceConnection` to your service connection name.
   - Set `appName` to your globally unique App Service name.
5. Push the repository to Azure Repos.
6. Create a pipeline using the existing `/azure-pipelines.yml`.
7. Run it. Build and Test run first; Deploy runs only for successful `main` builds.

For Azure Repos Git pull-request validation, configure a Build validation
branch policy on `main`; YAML `pr:` triggers are not used for Azure Repos Git.

## Important deployment note

The pipeline ZIP includes the repository source tree. For a production
deployment, keep generated files, secrets, virtual environments, and local
configuration out of the repository. Do not commit credentials or `.env` files.

The App Service deployment uses Oryx build automation to install the
production dependencies from `requirements.txt`. Configure the App Service
startup command as described in `docs/deployment-guide.md`.

## Endpoints

- `/` - HTML home page
- `/health` - JSON health status
- `/api/info` - JSON application metadata

## Cleanup

If you created a dedicated resource group only for this practice project,
delete it when finished to avoid ongoing Azure charges:

```bash
az group delete --name rg-flask-devops --yes --no-wait
```
=======
# python-flask-azure-devops
Basic Python WebApp
>>>>>>> ec4a8f2d1ba6e098ff152cc34f02aefacc928b69
