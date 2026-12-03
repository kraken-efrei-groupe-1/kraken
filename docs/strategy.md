# Stratégie CI et orchestration

GitHub Actions est retenu pour la CI. Le workflow réutilisable garde la détection, les contrôles et les images dans un seul dépôt. Chaque dépôt de job ne conserve qu'un appel à ce workflow. Jenkins permettrait de gérer les mêmes étapes, mais demanderait un serveur, des mises à jour et l'entretien des agents. Pour le volume du projet, les runners GitHub évitent cette maintenance et le cache pip réduit le temps de vérification. La plateforme reste maintenable car un changement commun se fait dans `kraken`.

Airflow est retenu pour l'ordonnancement. Il donne une vue des DAGs, des tentatives et des journaux, et `DockerOperator` lance les mêmes images que celles testées en CI. Un cron système serait plus léger pour un seul script, mais il fournirait moins de suivi des tâches et devrait être configuré sur la machine. Le DAG généré depuis le manifeste évite de recopier la planification à la main.

Les personnes qui créent les jobs travaillent sur des branches courtes. Une PR déclenche détection, validation du manifeste, lint, tests et build. Une autre personne relit le changement avant la fusion dans `main` quand le groupe comporte plusieurs membres. La CI publie l'image et le DAG uniquement après cette fusion. Le dépôt `deployments` est alimenté par la deploy key de la CI. Airflow lit son état avec git-sync.
