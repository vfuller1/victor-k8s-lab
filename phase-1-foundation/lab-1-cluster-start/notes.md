# Lab 1: Start the Kubernetes Cluster

## Objective

Start a local Kubernetes cluster using Minikube, verify it is running, and understand the basic components that make up a cluster.

By the end of this lab you will be able to:

- Start and stop a Minikube cluster
- Confirm your `kubectl` context is pointing to the correct cluster
- Identify the node and its role
- Locate the control plane endpoint

---

## Step-by-Step Instructions

### 1. Start the Cluster

```bash
minikube start
```

This downloads the Kubernetes components (if first run), creates a virtual machine or container, and bootstraps a single-node cluster.

**Expected output (abbreviated):**

```
😄  minikube v1.xx.x on darwin/amd64
✨  Using the docker driver
📦  Preparing Kubernetes v1.xx.x ...
🏄  Done! kubectl is now configured to use "minikube" cluster
```

### 2. Verify the Active Context

```bash
kubectl config current-context
```

**Expected output:**

```
minikube
```

This confirms `kubectl` is configured to communicate with your Minikube cluster. If you had multiple clusters, this tells you which one commands will target.

### 3. List the Nodes

```bash
kubectl get nodes
```

**Expected output:**

```
NAME       STATUS   ROLES           AGE   VERSION
minikube   Ready    control-plane   1m    v1.xx.x
```

| Column | Meaning |
|--------|---------|
| `NAME` | Hostname of the node |
| `STATUS` | `Ready` means the node is healthy and accepting workloads |
| `ROLES` | `control-plane` indicates this node runs the Kubernetes management components |
| `AGE` | Time since the node joined the cluster |
| `VERSION` | Kubernetes version running on the node |

### 4. Get Cluster Info

```bash
kubectl cluster-info
```

**Expected output:**

```
Kubernetes control plane is running at https://127.0.0.1:xxxxx
CoreDNS is running at https://127.0.0.1:xxxxx/api/v1/namespaces/kube-system/services/kube-dns:dns/proxy
```

This shows the API server endpoint and the cluster DNS service. All `kubectl` commands communicate through this API server.

---

## Key Concepts

### Control Plane vs Worker Node

A production Kubernetes cluster has two types of machines:

| Component | Role |
|-----------|------|
| **Control Plane** | The brain of the cluster. Runs the API server, scheduler, controller manager, and etcd (the cluster database). Decides *where* pods run, *what* the desired state is, and *how* to get there. |
| **Worker Node** | The muscle. Runs the kubelet agent and a container runtime (e.g., Docker, containerd). Actually executes your application containers. |

In Minikube, a **single node** acts as both the control plane and the worker. That's why you see `control-plane` in the roles column — your workloads run on the same machine that manages the cluster.

```
┌──────────────────────────────────────┐
│           Minikube Node              │
│                                      │
│  ┌──────────────┐ ┌───────────────┐  │
│  │ Control Plane│ │  Worker       │  │
│  │              │ │               │  │
│  │ API Server   │ │ kubelet       │  │
│  │ Scheduler    │ │ Container     │  │
│  │ Controller   │ │ Runtime       │  │
│  │ etcd         │ │ (your pods)   │  │
│  └──────────────┘ └───────────────┘  │
└──────────────────────────────────────┘
```

---

## Troubleshooting

### `minikube start` hangs or fails

- **Docker not running:** Ensure Docker Desktop is started before running `minikube start`.
- **Insufficient resources:** Minikube needs at least 2 CPUs and 2 GB of memory. Check with:
  ```bash
  minikube config view
  ```
- **Stale cluster state:** Delete and recreate the cluster:
  ```bash
  minikube delete
  minikube start
  ```

### `kubectl get nodes` returns "The connection to the server was refused"

- The cluster is not running. Start it with `minikube start`.
- Your context may be pointing to a different cluster. Check with:
  ```bash
  kubectl config current-context
  ```
  Switch back with:
  ```bash
  kubectl config use-context minikube
  ```

### Node status shows `NotReady`

- The cluster is still initializing. Wait 30–60 seconds and try again.
- Check node conditions for more detail:
  ```bash
  kubectl describe node minikube
  ```

---

## Commands Reference

| Command | Purpose |
|---------|---------|
| `minikube start` | Create and start the local cluster |
| `minikube stop` | Stop the cluster (preserves state) |
| `minikube delete` | Destroy the cluster entirely |
| `kubectl config current-context` | Show which cluster kubectl is targeting |
| `kubectl get nodes` | List all nodes and their status |
| `kubectl cluster-info` | Show control plane and DNS endpoints |
| `kubectl describe node minikube` | Detailed information about the node |

---

## Notes

*Use this space to record your own observations as you work through the lab.*