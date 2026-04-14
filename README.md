# K8s-LLM-Observability Stack 🤖📊

A production-ready (demo) deployment of an Open Source LLM (TinyLlama) on a Kubernetes cluster with real-time health monitoring using Prometheus and Grafana. Built for the DrDroid DevRel Assignment.
ADD KIND CREATE CLUSTER FOR THIS!!

## 🚀 Architecture
- **Infrastructure:** Kubernetes (Kind - Kubernetes in Docker)
- **LLM Engine:** Ollama (running TinyLlama 1.1B)
- **Monitoring:** Prometheus & Grafana (via kube-prometheus-stack)
- **Interface:** Streamlit (Python)

---

## 🛠️ Quick Start Instructions

### 1. Cluster Initialization
First, ensure you have a clean environment and create the cluster.

```bash
# Clean up any old configs
sudo rm -rf /etc/rancher
unset KUBECONFIG

# Create the cluster
kind create cluster --name drdroid-llm

# Export kubeconfig to ensure kubectl can talk to the cluster
kind export kubeconfig --name drdroid-llm
```

### 2. Deploy the LLM Stack
Apply the manifest which includes resource limits and liveness probes for reliability.

```bash
# Apply deployment and service
kubectl apply -f llm-stack.yaml

# Wait for the pod to reach 'Running' status
kubectl get pods -w

# Download the model weights (TinyLlama) inside the pod
kubectl exec -it $(kubectl get pods -l app=ollama -o name) -- ollama pull tinyllama
```

### 3. Deploy Observability (Grafana/Prometheus)
```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# Minimal footprint install for Codespaces
helm install obs prometheus-community/kube-prometheus-stack \
  --set prometheus.prometheusSpec.resources.requests.memory=300Mi \
  --set grafana.adminPassword=admin
```

---

## 🌐 Connecting the Components
You need to open three tunnels to link the K8s internal network to your local environment/Codespace.

| Component | Port Forward Command | Access URL |
| :--- | :--- | :--- |
| **LLM API** | `kubectl port-forward svc/ollama-service 11434:11434` | `http://localhost:11434` |
| **Grafana** | `kubectl port-forward svc/obs-grafana 3000:80` | `http://localhost:3000` |
| **Chatbot UI** | `python -m streamlit run app.py` | `http://localhost:8501` |
# 1. Install the missing modules
pip install streamlit requests

# 2. Run it (using 'python3' to be safe)
python3 -m streamlit run app.py
---

## 📈 Monitoring Guide
1. Login to **Grafana** (User: `admin` | Pass: `admin`).
2. Navigate to **Dashboards** -> **Compute Resources / Pod**.
3. Select the `ollama` pod from the dropdown.
4. Run a prompt in the Chatbot UI and observe the CPU/RAM spikes in real-time. This confirms the infrastructure's response to LLM workloads.

---

## 🔧 Troubleshooting
- **Connection Refused (8080):** This usually means the KUBECONFIG is pointing to the wrong place. Run `kind export kubeconfig --name drdroid-llm`.
- **Streamlit Command Not Found:** Use `python -m streamlit run app.py` to ensure the package is pulled from the correct Python path.
- **Port 3000 Error:** Ensure the Grafana pod is fully `1/1 Ready` before starting the port-forward.

---

## 📝 Bonus: Comparative Analysis Task
To complete the assignment, run 10 prompts through this UI and compare them against **Gemini/OpenAI** on:
1. **Inference Speed** (Latency)
2. **Response Quality** (Factuality/Formatting)
3. **Cost** (Local compute vs. Token pricing)

---

### Links
- **Portfolio:** [kasbu.bio/heyyayush](https://kasbu.bio/heyyayush)
- **Project Repo:** [Your GitHub Link Here]

