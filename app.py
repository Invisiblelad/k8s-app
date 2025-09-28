from fastapi import FastAPI, HTTPException
from config import get_k8s_client

app = FastAPI(title="Kubernetes Helper API", version="1.0")
core_v1 = get_k8s_client()


@app.get("/namespaces")
def list_namespaces():
    """List all namespaces"""
    try:
        namespaces = core_v1.list_namespace()
        return [ns.metadata.name for ns in namespaces.items]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/pods/{namespace}")
def list_pods(namespace: str):
    """List all pods in a given namespace"""
    try:
        pods = core_v1.list_namespaced_pod(namespace=namespace)
        return [
            {
                "name": pod.metadata.name,
                "status": pod.status.phase,
                "node": pod.spec.node_name,
            }
            for pod in pods.items
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/logs/{namespace}/{pod}")
def get_pod_logs(namespace: str, pod: str, container: str = None):
    """Fetch logs from a pod (optionally specify container)"""
    try:
        logs = core_v1.read_namespaced_pod_log(
            name=pod, namespace=namespace, container=container
        )
        return {"pod": pod, "logs": logs.splitlines()[-50:]}  # last 50 lines
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
