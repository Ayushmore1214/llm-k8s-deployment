# K8s LLM Observability Stack

This project demonstrates how to deploy an Open Source LLM (TinyLlama) on a Kubernetes cluster using Kind, with monitoring provided by Prometheus and Grafana.

## Prerequisites
- Docker installed and running
- kubectl installed
- Helm installed
- Python 3.8+ installed

## 1. Environment Cleanup and Cluster Setup
If you previously had K3s or other configurations, clean them up first to avoid port and permission conflicts.

```bash
# Remove old configuration directories
sudo rm -rf /etc/rancher

# Reset Kubeconfig environment variable
unset KUBECONFIG

# Install Kind binary (Linux AMD64)
curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.22.0/kind-linux-amd64
chmod +x ./kind
sudo mv ./kind /usr/local/bin/kind

# Create the cluster
kind create cluster --name drdroid-llm

# Link kubectl to the new Kind cluster
kind export kubeconfig --name drdroid-llm
```

## 2. Deploy LLM Infrastructure
We use Ollama to serve the LLM inside the cluster.

```bash
# Apply the Kubernetes manifest
kubectl apply -f llm-stack.yaml

# Monitor the pod status until it is 'Running'
kubectl get pods -w

# Download the TinyLlama model into the running pod
kubectl exec -it $(kubectl get pods -l app=ollama -o name) -- ollama pull tinyllama
```

## 3. Install Monitoring Stack
Use Helm to deploy a lightweight version of Prometheus and Grafana.

```bash
# Add and update the Prometheus community repo
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

# Install the monitoring stack with a set password and low memory requests
helm install obs prometheus-community/kube-prometheus-stack \
  --set prometheus.prometheusSpec.resources.requests.memory=300Mi \
  --set grafana.adminPassword=admin
```

## 4. Application Access (Port Forwarding)
Because the services are inside the Kubernetes network, you must forward the ports to access them locally. Open three separate terminal tabs for these commands:

**Tab 1: LLM API**
```bash
kubectl port-forward svc/ollama-service 11434:11434
```

**Tab 2: Grafana Dashboard**
```bash
kubectl port-forward svc/obs-grafana 3000:80
```

**Tab 3: Launch Chatbot UI**
```bash
# Install UI dependencies
pip install streamlit requests

# Run the application
python3 -m streamlit run app.py
```

## 5. Usage and Monitoring
1. Open the Chatbot UI in your browser (usually `http://localhost:8501`).
2. Open Grafana in your browser at `http://localhost:3000`.
3. Login to Grafana with:
   - **User:** admin
   - **Password:** admin
4. Navigate to **Dashboards -> Compute Resources / Pod** and select the **ollama** pod.
5. Interact with the Chatbot and observe the CPU and Memory usage spikes in the Grafana dashboard.
