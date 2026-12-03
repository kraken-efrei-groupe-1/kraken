# Architecture et preuves

```text
dépôt de job → Kraken (detect → manifeste → lint → tests → build)
                                                ↓ main
                                        image GHCR avec tag SHA
                                                ↓
                                 DAG généré → deployments
                                                ↓ git-sync
                                           Airflow → conteneur
```

`scripts/detect.py` lit les marqueurs à la racine du dépôt. `schema/kraken.schema.json` définit les champs du manifeste et `scripts/validate_manifest.py` vérifie ce fichier dans la PR. Le workflow `.github/workflows/kraken.yml` choisit les contrôles propres au type. `images/<type>/Dockerfile.standalone` construit un job sans Dockerfile; `Dockerfile.base` fournit les instructions ONBUILD pour un Dockerfile limité à `FROM ghcr.io/kraken-efrei-groupe-1/kraken-<type>`.

La CI fournit un artefact JUnit XML pour Python, `run_results.json` pour dbt et le notebook exécuté pour un notebook. Chaque artefact est visible en bas de la page du run GitHub Actions du dépôt de job, y compris si l'étape de test échoue.

Runs de référence : [Python](https://github.com/kraken-efrei-groupe-1/kraken-demo-python/actions/runs/47052733423), [dbt](https://github.com/kraken-efrei-groupe-1/kraken-sample-dbt/actions/runs/47052746064), [notebook](https://github.com/kraken-efrei-groupe-1/kraken-sample-notebook/actions/runs/47052752170). Les trois PR en échec citées dans le README montrent que la règle de protection de `main` attend les contrôles de détection, qualité et construction.
