# 🚀 Kafka-on-Kubernetes Streaming Pipeline

This repository demonstrates a professional migration of an Event-Driven Architecture from local scripts to a **Kubernetes-orchestrated Confluent Platform**.

## 🏗️ Architecture
- **Orchestration:** [Kubernetes (kind)](https://kind.sigs.k8s.io/)
- **Operator:** [Confluent for Kubernetes (CFK)](https://www.confluent.io/product/confluent-for-kubernetes/)
- **Message Broker:** Confluent Server v7.5.0
- **Data Governance:** Confluent Schema Registry (Avro V3)
- **Environment:** WSL2 / Docker Desktop

## ✅ Today's Milestones (March 18, 2026)
- **Cluster Initialization:** Provisioned a local K8s cluster using `kind`.
- **Operator Deployment:** Installed and configured the Confluent Operator for automated cluster management.
- **Image Sideloading:** Resolved `ImagePullBackOff` constraints by manually sideloading 940MB+ Confluent images into the cluster nodes.
- **Service Mesh:** Established connectivity via `kubectl port-forward` to bridge the host Python environment with the K8s internal network.

## 📊 Deployment Status
| Component | Status | Role |
| :--- | :--- | :--- |
| `confluent-operator` | **Running** | Cluster Orchestration |
| `zookeeper-0` | **Running** | Coordination |
| `kafka-0` | **Running** | Event Streaming |
| `schemaregistry-0` | **Running** | Schema Governance |

---
*Developed by Pranav-git08*
