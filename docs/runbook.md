# Déployer, corriger et ajouter un job

## Ajouter un job

Créez un dépôt public dans `kraken-efrei-groupe-1`. Placez à la racine soit `requirements.txt` et `app/main.py`, soit `dbt_project.yml` avec `profiles.yml`, soit `main.ipynb`. Une seule règle doit correspondre. `requirements-dev.txt` est facultatif. Pour planifier le job, ajoutez `kraken.yml` avec `schedule` et, si nécessaire, `retries`, `retry_delay_minutes`, `timeout_minutes` et `env`.

Le fichier `.github/workflows/ci.yml` appelle `kraken-efrei-groupe-1/kraken/.github/workflows/kraken.yml@main` sur les push et les PR, avec `contents: read`, `packages: write` et le secret `KRAKEN_DEPLOY_KEY`. Cette clé donne l'écriture au seul dépôt `deployments`. Une PR exécute les contrôles et le build. Une fusion sur `main` publie `ghcr.io/kraken-efrei-groupe-1/<job>:<sha>` et, si le manifeste existe, écrit un DAG dans `deployments`.

## Vérifier et revenir en arrière

Ouvrez le run dans Actions et téléchargez l'artefact de test. Vérifiez le tag SHA du package GHCR et le DAG dans `deployments/dags/dev`. Dans Airflow, déclenchez le DAG et lisez les logs de `run_job`. Pour revenir à une version antérieure, ouvrez une PR qui fait `git revert` du commit du dépôt de job. La CI reconstruit l'image et régénère le DAG pour le nouveau commit.

Si deux déploiements se croisent, le workflow fait `git pull --rebase` puis réessaie le push jusqu'à trois fois. Une erreur de manifeste doit être corrigée dans le dépôt de job avant la fusion de la PR.
