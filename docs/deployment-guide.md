# Start-to-end deployment guide

This guide takes the Flask project from a local folder to Azure App Service
using Azure DevOps Repos and a Build + Test + Deploy pipeline.

## 1. Prerequisites

- Python 3.12
- Git
- Azure CLI
- An Azure subscription with permission to create App Service resources
- An Azure DevOps organization and project

## 2. Create the Azure resources

Sign in and select the intended subscription:

```bash
az login
az account show
az account set --subscription "<SUBSCRIPTION_ID>"
```

Create a resource group (change the region if desired):

```bash
az group create --name rg-flask-devops --location centralindia
```

Create a Linux App Service plan. `B1` is a paid tier; check current pricing
and quotas for your subscription before creating it:

```bash
az appservice plan create \
  --name asp-flask-devops \
  --resource-group rg-flask-devops \
  --sku B1 \
  --is-linux
```

Create a globally unique web app name and select the Python runtime:

```bash
az webapp create \
  --resource-group rg-flask-devops \
  --plan asp-flask-devops \
  --name <YOUR_UNIQUE_WEBAPP_NAME> \
  --runtime "PYTHON:3.12"
```

Enable build automation and set the application environment:

```bash
az webapp config appsettings set \
  --resource-group rg-flask-devops \
  --name <YOUR_UNIQUE_WEBAPP_NAME> \
  --settings SCM_DO_BUILD_DURING_DEPLOYMENT=true APP_ENV=production
```

Set an explicit Gunicorn startup command:

```bash
az webapp config set \
  --resource-group rg-flask-devops \
  --name <YOUR_UNIQUE_WEBAPP_NAME> \
  --startup-file "gunicorn --bind=0.0.0.0 --timeout 600 app:app --access-logfile '-' --error-logfile '-'"
```

## 3. Test locally

From the project root:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies and run tests:

```bash
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pytest -v
```

Run the app:

```bash
python app.py
```

Visit `http://127.0.0.1:5000`. Check `/health` and `/api/info`.

## 4. Push to Azure Repos

Create an empty Azure Repos repository, then from the project root:

```bash
git init
git add .
git commit -m "Initial Flask Azure DevOps project"
git branch -M main
git remote add origin <AZURE_REPOS_CLONE_URL>
git push -u origin main
```

If Git identity is not configured:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 5. Create the Azure service connection

In Azure DevOps:

1. Open Project settings -> Service connections.
2. Create an Azure Resource Manager service connection.
3. Prefer workload identity federation where available.
4. Name it `sc-azure-flask-devops`, or change the pipeline variable.
5. Scope permissions as narrowly as practical and ensure the identity can
   deploy to the target App Service.
6. Authorize the pipeline to use the service connection.

## 6. Configure the pipeline

Edit `azure-pipelines.yml` and set:

- `azureServiceConnection`: exact service connection name.
- `appName`: exact App Service name.

In Azure DevOps, select Pipelines -> New pipeline -> Azure Repos Git ->
select the repository -> Existing Azure Pipelines YAML file ->
`/azure-pipelines.yml`.

Run the pipeline. It performs:

1. Build: install dependencies, validate Python syntax, create ZIP artifact.
2. Test: run Pytest and publish JUnit test results.
3. Deploy: download the artifact and deploy to Linux App Service.

Deploy is restricted to successful builds from `main`.

For Azure Repos Git, configure pull-request validation through Repos ->
Branches -> main -> Branch policies -> Build validation. A YAML `pr:`
trigger is not supported for Azure Repos Git.

## 7. Verify deployment

Open:

`https://<YOUR_UNIQUE_WEBAPP_NAME>.azurewebsites.net`

Test the health endpoint:

```bash
curl https://<YOUR_UNIQUE_WEBAPP_NAME>.azurewebsites.net/health
```

Expected JSON includes `"status": "healthy"`.

## 8. Troubleshooting and logs

Enable application logging:

```bash
az webapp log config \
  --resource-group rg-flask-devops \
  --name <YOUR_UNIQUE_WEBAPP_NAME> \
  --application-logging filesystem \
  --level information
```

Stream logs:

```bash
az webapp log tail \
  --resource-group rg-flask-devops \
  --name <YOUR_UNIQUE_WEBAPP_NAME>
```

Common checks:

- `ModuleNotFoundError`: confirm `requirements.txt` is at the ZIP root and
  deployment build automation is enabled.
- HTTP 403 during deployment: check service connection authorization and
  Azure role assignments.
- Application startup failure: check the Gunicorn startup command and logs.
- Tests not discovered: ensure test files are named `test_*.py`.

## 9. Clean up Azure resources

App Service plans can incur charges. If this resource group is dedicated
to this exercise and you no longer need it, remove it:

```bash
az group delete --name rg-flask-devops --yes --no-wait
```

This deletes all resources inside that resource group. Verify it contains
nothing you need before running the command.
