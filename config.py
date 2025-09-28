from kubernetes import client, config
import os

def get_k8s_client():
    """
    Load Kubernetes configuration depending on environment.
    - If running inside cluster -> use in-cluster config
    - Else -> use local kubeconfig (~/.kube/config)
    """
    try:
        if os.getenv("KUBERNETES_SERVICE_HOST"):
            config.load_incluster_config()
        else:
            config.load_kube_config()
        return client.CoreV1Api()
    except Exception as e:
        raise RuntimeError(f"Failed to load Kubernetes config: {e}")
