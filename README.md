# Kraken — plateforme CI/CD du Sujet v2

Ce dépôt contient le workflow commun aux trois types de jobs. Les dépôts de jobs publics de l'organisation sont [Python](https://github.com/kraken-efrei-groupe-1/kraken-demo-python), [dbt](https://github.com/kraken-efrei-groupe-1/kraken-sample-dbt) et [notebook](https://github.com/kraken-efrei-groupe-1/kraken-sample-notebook). Le dépôt [deployments](https://github.com/kraken-efrei-groupe-1/deployments) reçoit les DAGs produits après fusion sur `main`.

## Parcours d'un changement

1. Le workflow du job appelle [`.github/workflows/kraken.yml`](.github/workflows/kraken.yml).
2. `detect.py` exige exactement un type ; `validate_manifest.py` contrôle le manifeste facultatif. La CI lance ensuite le lint et les tests adaptés au type, puis construit l'image.
3. Sur `main`, l'image reçoit le tag SHA du commit. Si `kraken.yml` existe, `render_dag.py` génère un DAG dans `deployments/dags/dev`.
4. Airflow lit `deployments` avec git-sync et lance l'image via DockerOperator.

| Type | Marqueur à la racine | Contrôles | Artefact |
|---|---|---|---|
| Python | `requirements.txt` et `app/main.py` | Ruff, pytest | `reports/junit.xml` |
| dbt | `dbt_project.yml` | SQLFluff, `dbt build` | `target/run_results.json` |
| Notebook | `main.ipynb` | nbqa Ruff, Papermill | notebook exécuté |

Un `Dockerfile` de job facultatif commence par `FROM ghcr.io/kraken-efrei-groupe-1/kraken-<type>`. Sans ce fichier, le Dockerfile standalone du type est utilisé. Les trois images de base ONBUILD sont publiées par [`publish-bases.yml`](.github/workflows/publish-bases.yml).

## Démonstration et documentation

- [Architecture et artefacts](docs/architecture.md)
- [Choix de la CI et de l'orchestrateur](docs/strategy.md)
- [Ajouter un job, vérifier et revenir en arrière](docs/runbook.md)
- [Configuration Airflow locale](airflow/docker-compose.yml)
- [CI Python réussie](https://github.com/kraken-efrei-groupe-1/kraken-demo-python/actions/runs/47052733423), [CI dbt réussie](https://github.com/kraken-efrei-groupe-1/kraken-sample-dbt/actions/runs/47052746064), [CI notebook réussie](https://github.com/kraken-efrei-groupe-1/kraken-sample-notebook/actions/runs/47052752170)
- PR de démonstration bloquées : [manifeste invalide](https://github.com/kraken-efrei-groupe-1/kraken-demo-python/pull/3), [deux types](https://github.com/kraken-efrei-groupe-1/kraken-demo-python/pull/4), [pytest en échec](https://github.com/kraken-efrei-groupe-1/kraken-demo-python/pull/5)

Les consignes utiles à la création d'un job sont reprises dans le runbook.
