# TaskTracker API

Petit service REST Flask qui gère une liste de tâches : créer une tâche, lister les
tâches, marquer une tâche comme terminée, et indiquer son état de santé. C'est le
projet fil rouge du laboratoire DevOps SWE 3402 : tests, pipeline CI, conteneur,
Kubernetes, infrastructure as code et supervision se construisent autour de lui.

## Installation et lancement

```bash
make install     # crée .venv et installe les dépendances
make run         # démarre le serveur sur http://127.0.0.1:5000
curl -s localhost:5000/health
```

Ou avec le script : `./setup.sh --run` (options : `--python PATH`, `--run`, `--help`).

## API

| Method | Path                   | Description                      |
|--------|------------------------|----------------------------------|
| GET    | `/health`              | status and version               |
| GET    | `/tasks`               | list all tasks                   |
| GET    | `/tasks?done=true`     | list completed tasks             |
| GET    | `/tasks?done=false`    | list pending tasks               |
| POST   | `/tasks`               | create a task (`{"title": ...}`) |
| PATCH  | `/tasks/<id>/complete` | mark a task as done              |
| DELETE | `/tasks/<id>`          | delete a task (204, or 404)      |

## Cibles du Makefile

`make help` les liste : `help`, `install`, `run`, `test`, `lint`, `format`, `clean`.

## Équipe

- Bedoubwan Ngollo Hasmine Calixte Lagloire (travail individuel)
