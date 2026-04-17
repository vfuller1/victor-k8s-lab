# Visit Tracker — Test App

A minimal Python Flask app that proves the full stack works:
**nginx ← Visit Tracker → MySQL → PersistentVolume**

Every time you refresh the page, it inserts a row into MySQL and lists the recent visits — including which pod served the request.

---

## How to Build & Deploy

### 1. Point Docker at Minikube's daemon

This lets you build the image directly inside Minikube (no registry needed):

```powershell
& minikube -p minikube docker-env --shell powershell | Invoke-Expression
```

### 2. Build the image

```powershell
cd phase-1-foundation/lab-6-yaml-manifests/test-app
docker build -t visit-tracker:latest .
```

### 3. Deploy the full stack (if not already running)

```bash
kubectl apply -f ../nginx-deployment-training.yaml
kubectl apply -f ../mysql-pv.yaml
kubectl apply -f ../mysql-deployment.yaml
kubectl apply -f visit-tracker-deployment.yaml
```

### 4. Wait for pods to be ready

```bash
kubectl get pods -w
```

### 5. Open in browser

```bash
minikube service nginx-training --url
```

Open the URL — nginx proxies traffic to visit-tracker. You should see a page showing visit records. Refresh a few times and watch:
- New rows appear in the table
- The **Pod** column alternates between the two replicas (load balancing)
- Data survives if you delete and recreate the visit-tracker pods (stored in MySQL on the PV)

---

## What This Tests

| Concept | How It's Tested |
|---------|----------------|
| **Deployments** | visit-tracker runs 2 replicas |
| **Services** | NodePort exposes the app; headless Service connects to MySQL |
| **DNS discovery** | App finds MySQL via `mysql-training:3306` |
| **PersistentVolume** | Delete the MySQL pod → data still exists when it restarts |
| **Readiness probes** | `/healthz` endpoint gates traffic |

---

## Teardown

```bash
kubectl delete -f visit-tracker-deployment.yaml
```
