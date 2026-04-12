# Kubernetes Cheatsheet

Quick reference for the most common commands used throughout this lab.

---

## Minikube

| Command | What It Does |
|---------|--------------|
| `minikube start` | Start the local cluster |
| `minikube stop` | Stop the cluster (keeps state) |
| `minikube delete` | Destroy the cluster |
| `minikube status` | Check if the cluster is running |
| `minikube dashboard` | Open the Kubernetes web UI |

---

## Cluster & Nodes

| Command | What It Does |
|---------|--------------|
| `kubectl cluster-info` | Show API server and DNS endpoints |
| `kubectl get nodes` | List all nodes |
| `kubectl describe node <name>` | Detailed info about a node |
| `kubectl config current-context` | Show which cluster kubectl targets |

---

## Pods

| Command | What It Does |
|---------|--------------|
| `kubectl get pods` | List pods in the default namespace |
| `kubectl get pods -o wide` | List pods with IP and node info |
| `kubectl describe pod <name>` | Full details, events, and conditions |
| `kubectl logs <pod-name>` | View container stdout logs |
| `kubectl logs <pod-name> -f` | Stream logs in real time |
| `kubectl exec -it <pod-name> -- /bin/sh` | Open a shell inside the pod |
| `kubectl delete pod <name>` | Delete a pod |

---

## Deployments

| Command | What It Does |
|---------|--------------|
| `kubectl get deployments` | List all deployments |
| `kubectl create deployment <name> --image=<image>` | Create a deployment imperatively |
| `kubectl scale deployment <name> --replicas=<n>` | Scale to n replicas |
| `kubectl set image deployment/<name> <container>=<image>` | Update the container image |
| `kubectl rollout status deployment/<name>` | Watch a rollout in progress |
| `kubectl delete deployment <name>` | Delete a deployment |

---

## Services

| Command | What It Does |
|---------|--------------|
| `kubectl get svc` | List all services |
| `kubectl expose deployment <name> --type=NodePort --port=<port>` | Expose a deployment as a service |
| `kubectl describe svc <name>` | Full details about a service |
| `kubectl delete svc <name>` | Delete a service |
| `minikube service <name> --url` | Get the external URL (Minikube only) |

---

## YAML Manifests

| Command | What It Does |
|---------|--------------|
| `kubectl apply -f <file.yaml>` | Create or update resources from a file |
| `kubectl apply -f <directory>/` | Apply all YAML files in a directory |
| `kubectl delete -f <file.yaml>` | Delete resources defined in a file |
| `kubectl diff -f <file.yaml>` | Preview changes before applying |

---

## Useful Flags

| Flag | Purpose |
|------|---------|
| `-n <namespace>` | Target a specific namespace |
| `-o wide` | Show extra columns (IPs, nodes) |
| `-o yaml` | Output full YAML definition |
| `-o json` | Output as JSON |
| `--watch` or `-w` | Continuously watch for changes |
| `--all-namespaces` or `-A` | Show resources across all namespaces |