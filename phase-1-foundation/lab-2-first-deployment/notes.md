# Lab 2: Deploy Your First Application

## Objective

Create your first Kubernetes Deployment using `kubectl`, verify it is running, and understand how Deployments and Pods relate to each other.

By the end of this lab you will be able to:

- Create a Deployment from the command line
- Check the status of Deployments and Pods
- Explain what happens behind the scenes when you run `kubectl create deployment`

---

## Step-by-Step Instructions

### 1. Create a Deployment

```bash
kubectl create deployment nginx --image=nginx --replicas=2
```

This tells Kubernetes: "Run two instances of the `nginx` container image, managed by a Deployment named `nginx`."

**Expected output:**

```
deployment.apps/nginx created
```

### 2. Verify the Deployment

```bash
kubectl get deployments
```

**Expected output:**

```
NAME    READY   UP-TO-DATE   AVAILABLE   AGE
nginx   2/2     2            2           10s
```

| Column | Meaning |
|--------|--------|
| `READY` | Pods running / pods desired (e.g., `2/2`) |
| `UP-TO-DATE` | Pods updated to the latest spec |
| `AVAILABLE` | Pods ready to serve traffic |

### 3. Verify the Pod

```bash
kubectl get pods
```

**Expected output:**

```
NAME                     READY   STATUS    RESTARTS   AGE
nginx-676b6c5db-x4rjk   1/1     Running   0          20s
nginx-676b6c5db-m7p2w   1/1     Running   0          20s
```

The pod name is auto-generated: `<deployment-name>-<replicaset-hash>-<pod-hash>`.

### 4. Get More Detail

```bash
kubectl get pods -o wide
```

This adds columns for the pod's IP address and the node it was scheduled on.

---

## Key Concept: Deployment → ReplicaSet → Pod

When you create a Deployment, Kubernetes doesn't just launch a container. It creates a chain of objects:

```
Deployment
  └── ReplicaSet
        └── Pod
              └── Container (nginx)
```

| Object | Responsibility |
|--------|---------------|
| **Deployment** | Declares the desired state (which image, how many replicas). Manages rollouts and rollbacks. |
| **ReplicaSet** | Ensures the correct number of identical Pods are running at all times. Created automatically by the Deployment. |
| **Pod** | The smallest deployable unit. Wraps one or more containers that share networking and storage. |

**Why does this matter?**

- If a Pod crashes, the ReplicaSet notices and creates a replacement.
- If you update the image, the Deployment creates a *new* ReplicaSet and gradually shifts traffic — that's a rolling update.
- You almost never create Pods or ReplicaSets directly. The Deployment handles it.

You can see the ReplicaSet that was created:

```bash
kubectl get replicasets
```

---

## Troubleshooting

### Pod status is `ImagePullBackOff` or `ErrImagePull`

The container image could not be downloaded. Common causes:

- Typo in the image name. Double-check with:
  ```bash
  kubectl describe pod <pod-name>
  ```
  Look for the `Events` section at the bottom for the exact error.
- Private image without credentials configured.
- No internet access from the node.

### Pod status is `Pending`

The scheduler cannot place the Pod on a node. Possible reasons:

- Cluster has no available nodes (`kubectl get nodes` — is the node `Ready`?).
- Resource requests exceed node capacity.

### Pod status is `CrashLoopBackOff`

The container starts and immediately exits. Check the logs:

```bash
kubectl logs <pod-name>
```

### Deployment shows `0/1` in READY

The Pod hasn't passed its readiness check yet, or it failed to start. Describe the Deployment for more context:

```bash
kubectl describe deployment nginx
```

---

## Cleanup

When you're done experimenting, delete the Deployment:

```bash
kubectl delete deployment nginx
```

This removes the Deployment, its ReplicaSet, and all associated Pods.

---

## Commands Reference

| Command | Purpose |
|---------|---------|
| `kubectl create deployment nginx --image=nginx --replicas=2` | Create a Deployment with 2 replicas |
| `kubectl get deployments` | List Deployments |
| `kubectl get pods` | List Pods |
| `kubectl get pods -o wide` | List Pods with extra detail |
| `kubectl get replicasets` | List ReplicaSets |
| `kubectl describe pod <name>` | Full detail on a specific Pod |
| `kubectl delete deployment nginx` | Delete the Deployment and its Pods |

---

## Notes

*Use this space to record your own observations as you work through the lab.*