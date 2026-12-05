[![CI](https://github.com/Sohil8639/devops-ai-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/Sohil8639/devops-ai-portfolio/actions/workflows/ci.yml)

# DevOps + AI Portfolio

Four small, free projects that share one app:

| # | Project | Skill it proves | Cost |
|---|---------|-----------------|------|
| 1 | `terraform/` | Terraform / IaC on AWS | Free (VPC, subnet, SG, S3 only) |
| 2 | `k8s/` | Kubernetes | Free (kind on your laptop) |
| 3 | `.github/workflows/ci.yml` | GitHub Actions CI/CD | Free (public repo) |
| 4 | `monitoring/` | Prometheus / Grafana | Free (runs in kind) |

Prerequisites: Docker Desktop, `kubectl`, `kind`, `helm`, `terraform`, Python 3.12, Git, a GitHub account, an AWS account (free tier).

---

## Project 0: Run the app locally (10 min)

```bash
cd app
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v
python app.py            # http://localhost:8080  /health  /metrics
```

## Project 1: Terraform on AWS (about 2 hours)

1. Create an IAM user with an access key, or use `aws configure` with a user that has limited permissions.
2. Set a billing alarm or budget of $1 in AWS Billing first.

```bash
cd terraform
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply          # type yes
terraform output
terraform destroy        # ALWAYS destroy when finished
```

Stretch goals (these are the interview talking points):
- Move the code into a reusable `modules/network` module.
- Add a remote backend (S3 + DynamoDB lock).
- Add a `staging.tfvars` and `prod.tfvars`.

## Project 2: Kubernetes on kind (about 3 hours)

```bash
docker build -t demo-app:local ./app
kind create cluster --name portfolio --config k8s/kind-config.yaml
kind load docker-image demo-app:local --name portfolio
kubectl apply -f k8s/
kubectl get pods,svc
curl localhost:8080/health
```

Practice (what interviewers ask):
```bash
kubectl scale deployment demo-app --replicas=4
kubectl set image deployment/demo-app demo-app=demo-app:local   # rolling update
kubectl rollout status deployment/demo-app
kubectl rollout undo deployment/demo-app
kubectl logs deploy/demo-app
kubectl describe pod <name>
```
Stretch goals: add a ConfigMap, a Secret, an HPA and a Helm chart.

## Project 3: GitHub Actions (about 1.5 hours)

1. Create a **public** GitHub repo and push this folder to it.
2. Open the Actions tab. The workflow runs tests, validates Terraform, then builds and pushes the image to GHCR.
3. Make the package public: GitHub -> your profile -> Packages -> demo-app -> Settings.

Stretch goals: add a Trivy security scan, a status badge, and OIDC login to AWS instead of stored keys.

## Project 4: Prometheus + Grafana (about 3 hours)

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace
kubectl apply -f monitoring/servicemonitor.yaml

kubectl -n monitoring port-forward svc/monitoring-grafana 3000:80
# login: admin / prom-operator
```

Generate traffic: `for i in $(seq 1 200); do curl -s localhost:8080/ > /dev/null; done`

In Grafana -> Explore, try these PromQL queries:
- `sum(rate(app_requests_total[1m]))`
- `histogram_quantile(0.95, sum(rate(app_request_latency_seconds_bucket[5m])) by (le))`

Take a screenshot of your dashboard and add it to this README.

---

## CV bullets (use only what you have actually completed)

- Provisioned AWS networking (VPC, subnets, security groups) and S3 with **Terraform**, with remote state and reusable modules.
- Containerized a Python service and deployed it on **Kubernetes** with probes, resource limits and rolling updates.
- Built a **GitHub Actions** pipeline for test, Terraform validation, image build and push to GHCR.
- Implemented **Prometheus/Grafana** monitoring with custom app metrics, a ServiceMonitor and alert rules.
