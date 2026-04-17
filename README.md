# victor-k8s-lab Concept

A Kubernetes trouble shooting lab designed around one principle: **Build it. Break it. Fix it.**

## Architecture

![Kubernetes Lab Architecture](images/diagram.jpg)

## Overview

This project is a structured, break fix lab for trouble shooting Kubernetes from the ground up. Starting with a local Minikube cluster, the labs introduces a core concept — deploying apps, inspecting pods, exposing services, scaling workloads, and writing YAML manifests. The break-fix phase challenges you to diagnose and repair intentionally broken configurations.

No theory-only lectures. Every concept is learned by doing.

## Learning Philosophy

> **Build it** — Deploy real workloads on a local cluster.
> **Break it** — Introduce failures on purpose to see how Kubernetes behaves.
> **Fix it** — Use `kubectl` and observation skills to diagnose and resolve issues.

Mistakes are the curriculum. The goal isn't to avoid errors — it's to get fast at finding and fixing them.

## Folder Structure

```
victor-k8s-lab/
├── README.md
├── .gitignore
├── phase-1-foundation/
│   ├── cheatsheet.md
│   ├── lab-1-cluster-start/
│   │   └── notes.md
│   ├── lab-2-first-deployment/
│   │   └── notes.md
│   ├── lab-3-inspect-pods/
│   │   └── notes.md
│   ├── lab-4-expose-service/
│   │   └── notes.md
│   ├── lab-5-scale-deployment/
│   │   └── notes.md
│   └── lab-6-yaml-manifests/
│       ├── notes.md
│       └── nginx-deployment.yaml
└── phase-2-break-fix/
```

| Phase | Focus |
|-------|-------|
| **Phase 1 — Foundation** | Core Kubernetes concepts: clusters, pods, deployments, services, scaling, and YAML manifests. |
| **Phase 2 — Break & Fix** | Intentionally broken configurations to practice real-world debugging and troubleshooting. |

## Tools Used

| Tool | Purpose |
|------|---------|
| [Minikube](https://minikube.sigs.k8s.io/) | Local single-node Kubernetes cluster |
| [kubectl](https://kubernetes.io/docs/reference/kubectl/) | CLI for interacting with the cluster |
| [Docker](https://www.docker.com/) | Container runtime for Minikube |
| [VS Code](https://code.visualstudio.com/) | Editor with Kubernetes and YAML extensions |

## Getting Started

### Prerequisites

- Docker Desktop installed and running
- Minikube installed (`winget install minikube` or [install guide](https://minikube.sigs.k8s.io/docs/start/))
- kubectl installed (`winget install Kubernetes.kubectl` or [install guide](https://kubernetes.io/docs/tasks/tools/))

### Start Your Cluster

```bash
minikube start
```

Verify everything is working:

```bash
kubectl cluster-info
kubectl get nodes
```

### Work Through the Labs

1. Open the `phase-1-foundation/` directory.
2. Start with `lab-1-cluster-start/` and follow the notes in each lab sequentially.
3. Use `cheatsheet.md` as a quick reference for common commands.
4. Record your observations and commands in each lab's `notes.md`.

## License

This project is for personal learning purposes.