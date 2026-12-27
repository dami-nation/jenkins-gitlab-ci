# Jenkins to GitLab CI practice

This project uses a small Python API to practice moving a build from Jenkins to GitLab CI and deploying it to Kubernetes. The API returns sample room availability.

## What's in the ZIP?

All 11 files are inside the `hilton-pipeline-lab/` folder. Paths below start from that folder.

| File | What it does |
| --- | --- |
| `app.py` | Runs the API on port 8080. The `/health` endpoint reports readiness. The `/rooms` endpoint returns the number of available rooms. |
| `tests/test_api.py` | Starts a temporary copy of the app and checks three things: the room count, the health response, and a 404 response for an unknown route. |
| `Jenkinsfile` | Defines the original pipeline. Jenkins runs the tests, then builds a Docker image tagged with the Git commit. |
| `Dockerfile` | Tells Docker how to package the Python app and start it inside a container. |
| `.gitlab-ci.yml` | Defines the new pipeline. GitLab runs the tests and checks the Helm chart. On the default branch, it builds and scans the image, loads it into the local cluster, and deploys to staging. A manual job promotes the same image to simulated production. |
| `chart/Chart.yaml` | Identifies the Helm chart, the package used to deploy the app. It records the chart name and version. |
| `chart/values.yaml` | Sets deployment defaults, including which image to run and which endpoint to check for readiness. |
| `chart/templates/app.yaml` | Defines a Kubernetes Deployment that runs two copies of the app and a Service that routes traffic to ready pods. |
| `scripts/deploy.sh` | Installs or updates the app in the selected staging or production namespace, then checks the rollout. Both environments are local. |
| `.gitignore` | Tells Git to ignore Python cache folders and compiled Python files. |
| `README.md` | The ZIP's original guide covers setup, migration exercises, troubleshooting, and interview practice. |

On a Mac, press **Command + Shift + .** in Finder to show files whose names start with a dot.

Run
```bash
python3 app.py
```
Leave that Terminal window open. It may look like nothing happened. The app is waiting for a request.

Open these two addresses in the browser:

- `http://localhost:8080/health` should show `{"ready": true}`.
- `http://localhost:8080/rooms` should show `{"available": 8}`.

`localhost` is my own Mac. `8080` is the port where the app listens. The two `endpoints` I used, one reports whether the service is ready, the other returns the informatoion someone wants.

`ctrl + C` stops the app.


## Run the tests

Copy `app.py` and the entire `tests/` folder into your practice folder. From that folder, run:

```bash
python3 -m unittest discover -s tests -v
```

Expect three tests to pass. These are the checks the first Jenkins job will automate.


edit `app.py`, change available to availability, then run the test again 

```bash
python3 -m unittest discover -s tests -v
```

This time around it should fail

Go back and change availability back to available, test the code again, it should work now. We have confirmed something now, if the code is wrong, it will fail and let us know. 

## Save the working app in Git, and give Jenkins its first job

The point of this stage is to confirm that Jenkins passes the working code, and catches the same mistake I was able to catch by hand.

1. Save in Git 

Initialize git with:

```bash
git init
git status --short
```


