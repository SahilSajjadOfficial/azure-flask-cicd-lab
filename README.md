# Cloud Bookstore – Azure App Service CI/CD Lab

A small Flask bookstore deployed to **Azure App Service (Linux, Python 3.12)** through a **GitHub Actions** CI/CD pipeline. Every push to `main` builds, tests and redeploys the app automatically.

## Project structure

```
azure-flask-cicd-lab/
├── app.py                    # Flask app: routes "/" and "/books/<id>"
├── requirements.txt          # Flask + gunicorn (production web server)
├── templates/
│   ├── base.html             # Shared layout
│   ├── index.html            # Book list (home page)
│   └── book.html             # Book detail page
├── .github/workflows/
│   └── deploy.yml            # GitHub Actions pipeline
└── .gitignore
```

## Run locally (VS Code on Windows)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Flask bookstore"
git branch -M main
git remote add origin https://github.com/SahilSajjadOfficial/azure-flask-cicd-lab.git
git push -u origin main
```

## Azure setup

| Setting | Value |
|---|---|
| Resource group | `rg-bookstore-lab` |
| App Service plan | `plan-bookstore` (Linux, F1 Free) |
| Region | UAE North |
| Runtime | Python 3.12 |
| Startup command | `gunicorn --bind=0.0.0.0 --timeout 600 app:app` |
| App setting | `SCM_DO_BUILD_DURING_DEPLOYMENT=true` |

## Pipeline

`build` job: checkout → set up Python → install dependencies → smoke test → upload artifact.
`deploy` job: download artifact → `azure/login` with the `AZURE_CREDENTIALS` secret → `azure/webapps-deploy`.

Credentials live only in GitHub repository secrets, never in the code.
