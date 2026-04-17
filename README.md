# AVEVA Hybrid Cloud Infrastructure PoC

This Proof of Concept (PoC) demonstrates a hybrid infrastructure solution for AVEVA, focusing on supporting both on-premise and cloud-based development workflows.

**Key Components:**

*   **Infrastructure as Code (IaC):**  Terraform is used to provision and manage AWS resources (mocked implementation).
*   **Containerization:** Docker is used to build and package applications.
*   **Orchestration:** Kubernetes (K8s) conceptually used to manage and scale containerized applications.
*   **Service Fabric:**  Represents the on-premise component, also conceptually integrated.
*   **AVEVA Data Hub:** Simulated in the python code, this represents a critical AVEVA service requiring high availability.
*   **PowerShell:** Utilized conceptually for infrastructure management automation via scripts (not provided in sample).

**PoC Goals:**

*   Demonstrate IaC for AWS resource provisioning.
*   Simulate AVEVA Data Hub health checks and scaling.
*   Show a basic application deployment using Docker.
*   Represent a hybrid architecture across on-premise and cloud.

**Usage:**

1.  Install Terraform.
2.  Run `terraform init` and `terraform apply` within the `./terraform` directory (will not actually create anything due to mocking).
3.  Run `make test` to execute the Python tests.

**Limitations:**

*   This is a simplified PoC and does not provision actual AWS resources. The `src/main.py` file uses mocking to simulate AWS API calls.
*   Does not include full CI/CD pipelines or monitoring. 
*   PowerShell integration is conceptual only.
*   Service Fabric and Kubernetes integration are conceptual at this stage and do not have full operational deployment in this POC.

**Future Enhancements:**

*   Implement full AWS resource provisioning with Terraform.
*   Integrate with a CI/CD pipeline for automated deployments.
*   Add monitoring and alerting.
*   Develop PowerShell scripts for infrastructure management.
*   Demonstrate actual Service Fabric and Kubernetes deployments.