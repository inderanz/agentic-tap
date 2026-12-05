# Infrastructure specification boundary
No Terraform deployment generated without bank project, network, quota, region, IAM, KMS and feature approval. Use [AU deployment](../docs/architecture/australian-deployment-profile.md) and [qualification](../docs/delivery/v3-implementation-and-qualification.md). Separate state and identity per bank/env; approved IaC plan and two-person release where required. No live resources.

Use the official Agents CLI deployment scaffold after workload and security qualification.
