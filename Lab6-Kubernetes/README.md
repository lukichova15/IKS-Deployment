# Laboratory Work №6 — Kubernetes and Minikube

## Objective

Study Kubernetes architecture and deploy a local single-node Kubernetes cluster using Minikube.

## Environment

- Ubuntu 24.04 LTS
- Oracle VirtualBox
- Vagrant
- Docker
- Minikube v1.39.0
- Kubernetes v1.37.0
- kubectl

## Laboratory tasks

- Kubernetes cluster deployment
- Kubernetes Dashboard
- Nginx Pod and NodePort Service
- Deployment and replica scaling
- Kubernetes self-healing
- Custom Flask application
- ConfigMap
- Rolling Update
- LoadBalancer Service
- Metrics Server

## Start the cluster

    minikube start --driver=docker --memory=4096 --cpus=2

## Check cluster status

    minikube status
    kubectl get nodes
    kubectl get pods
    kubectl get services
    kubectl get deployments

## Kubernetes Dashboard

    minikube dashboard --url

## Build the Flask application

    cd flask-app
    docker build -t flask-k8s-app:2.0 .
    minikube image load flask-k8s-app:2.0

## Monitoring

    kubectl top nodes
    kubectl top pods

## Stop the cluster

    minikube stop

## Repository structure

- `flask-app/` — application source code and Dockerfile
- `manifests/` — exported Kubernetes resource configurations

The cluster is preserved for laboratory work demonstration.
