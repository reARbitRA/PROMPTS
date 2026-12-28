# AI-Powered Crisis Communication Distributor - Implementation Guide

- **Source Drive ID:** `1oNABGClo6aTUzo4DtAcFBYq1o6mib-I_`
- **Original Filename:** `implementation-guide.md`

This guide provides detailed instructions for deploying, configuring, and verifying the AI-Powered Crisis Communication Distributor in a production environment.

## 1. Prerequisites

Ensure the following components and credentials are in place before beginning the installation.

### 1.1. Hardware & Infrastructure

*   **Kubernetes Cluster:** A production-grade Kubernetes cluster (v1.25+) is required for high availability and resilience.
*   **Compute Nodes:** Minimum of 3 nodes, each with:
    *   4 vCPU
    *   16 GB RAM
    *   50 GB Disk Space
*   **Database:** A provisioned PostgreSQL instance (v14+) accessible from the Kubernetes cluster.
*   **Message Queue:** A provisioned RabbitMQ instance (or compatible AMQP broker) accessible from the Kubernetes cluster.
*   **Secret Management:** A secrets management solution like HashiCorp Vault or AWS Secrets Manager is strongly recommended.

### 1.2. Software

*   **kubectl:** v1.25+ installed and configured to connect to your Kubernetes cluster.
*   **Helm:** v3.10+ (Optional, but recommended for managing deployments).
*   **Docker:** A container registry (e.g., Docker Hub, ECR, GCR) to host the application image.
*   **Git:** For cloning the deployment repository.

### 1.3. Credentials & API Access

The following API keys and service credentials must be obtained and stored securely in your secrets manager:

*   **Incident Management System:** API token for reading incident data (e.g., ServiceNow, PagerDuty).
*   **Email Distribution Service:** API key for an enterprise email provider (e.g., SendGrid, AWS SES).
*   **SMS Distribution Service:** Account SID and Auth Token for an SMS provider (e.g., Twilio).
*   **Intranet/Collaboration Platform:**
    *   **Microsoft Teams/SharePoint:** OAuth 2.0 client ID and secret with appropriate Graph API permissions (`ChannelMessage.Send`, `Sites.ReadWrite.All`).
    *   **Slack:** Bot User OAuth Token with `chat:write` scope.
*   **Status Page Provider:** API key for your status page service (e.g., Statuspage.io).

## 2. Installation Steps

This procedure outlines a production deployment using Kubernetes.

1.  **Clone the Deployment Repository:**
    ```bash
    git clone <your-deployment-repository-url>
    cd crisis-comm-distributor
    ```

2.  **Configure Secrets:**
    Populate your chosen secrets manager with the credentials gathered in the prerequisites section. Create a Kubernetes `Secret` manifest to securely inject these into the application pods.

    Example `k8s-secrets.yaml`:
    ```yaml
    apiVersion: v1
    kind: Secret
    metadata:
      name: crisis-comm-secrets
    type: Opaque
    stringData:
      DATABASE_URL: "postgresql://user:password@host:5432/crisisdb"
      RABBITMQ_URL: "amqp://user:password@host:5672"
      INCIDENT_MGMT_API_KEY: "..."
      SENDGRID_API_KEY: "..."
      TWILIO_ACCOUNT_SID: "..."
      TWILIO_AUTH_TOKEN: "..."
      # Add other secrets as needed
    ```

3.  **Apply Secrets to Cluster:**
    ```bash
    kubectl apply -f k8s-secrets.yaml
    ```

4.  **Configure Deployment Manifest:**
    Review and update the `k8s-deployment.yaml` file. Pay close attention to resource requests/limits, replica counts for high availability, and environment variable mappings from the `ConfigMap` and `Secret`.

5.  **Apply Kubernetes Manifests:**
    Deploy the application components to your cluster.
    ```bash
    # Apply the configuration map
    kubectl apply -f k8s-configmap.yaml

    # Apply the main deployment, service, and ingress
    kubectl apply -f k8s-deployment.yaml
    ```

6.  **Run Database Migrations:**
    Once the application pods are running, execute the database migration job to set up the required schemas for the audit trail.
    ```bash
    kubectl apply -f k8s-db-migration-job.yaml
    ```

## 3. Configuration Details

The application is configured primarily through environment variables, which can be managed via a Kubernetes `ConfigMap`.

### 3.1. Environment Variables (`k8s-configmap.yaml`)

| Variable | Description | Default Value |
| --- | --- | --- |
| `LOG_LEVEL` | Logging verbosity. Options: `info`, `debug`, `warn`, `error`. | `info` |
| `PORT` | The port the application server will listen on. | `8080` |
| `ENABLE_LEGAL_REVIEW_BY_DEFAULT` | Sets the `legalReview` flag to `true` if not provided in the input. | `true` |
| `AI_DISCLOSURE_ENABLED` | Master switch to enable or disable the AI disclosure text. Required by EU AI Act Article 52. | `true` |
| `AI_DISCLOSURE_TEXT` | The exact text to be appended for AI-generated content. | `This message was generated with AI assistance` |
| `NIST_RMF_PROFILE` | The active NIST AI RMF profile for logging and governance checks. | `NIST-AI-RMF-1.0` |
| `ISO_22361_PROTOCOL_ID` | The default crisis communication protocol version to enforce. | `CCP-2025-v1.1` |
| `GDPR_APPLICABLE_REGIONS` | A comma-separated list of ISO 3166-1 alpha-2 codes where GDPR rules apply (e.g., for audience segmentation). | `AT,BE,BG,HR,CY,CZ,DK,EE,FI,FR,DE,...` |
| `CCPA_APPLICABLE_REGIONS` | A comma-separated list of regions where CCPA-like rules apply (e.g., US-CA). | `US-CA` |

### 3.2. Secret References

The deployment manifest must reference the Kubernetes `Secret` for sensitive values.

Example snippet from `k8s-deployment.yaml`:
```yaml
# ...
env:
  - name: DATABASE_URL
    valueFrom:
      secretKeyRef:
        name: crisis-comm-secrets
        key: DATABASE_URL
  - name: TWILIO_ACCOUNT_SID
    valueFrom:
      secretKeyRef:
        name: crisis-comm-secrets
        key: TWILIO_ACCOUNT_SID
# ...
```

## 4. Verification & Smoke Testing

Follow these steps to ensure the service is deployed and operating correctly.

1.  **Check Pod Status:**
    Verify that all application pods are in the `Running` state and have no restarts.
    ```bash
    kubectl get pods -l app=crisis-comm-distributor
    ```
    Expected output should show all pods with `STATUS` as `Running`.

2.  **Review Logs:**
    Check the logs of a running pod for any startup errors.
    ```bash
    kubectl logs -l app=crisis-comm-distributor --tail=100
    ```

3.  **Health Check:**
    Access the application's health check endpoint through its service or ingress.
    ```bash
    # If using a LoadBalancer service
    curl http://<EXTERNAL_IP>:<PORT>/health

    # Expected output: {"status": "ok"}
    ```

4.  **End-to-End Functional Test:**
    Submit a low-severity test incident to the API endpoint. This will trigger the entire reasoning framework, from validation to audit logging.

    ```bash
    curl -X POST http://<EXTERNAL_IP>:<PORT>/api/v1/distribute \
    -H "Content-Type: application/json" \
    -d '{
      "incidentId": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
      "severity": "Low",
      "verifiedFacts": [
        "A non-critical system experienced a brief service degradation.",
        "The issue was resolved within 5 minutes.",
        "No customer data was impacted."
      ],
      "affectedRegions": ["US"],
      "stakeholderGroups": ["employees"],
      "channels": ["email", "intranet"],
      "legalReview": false
    }'
    ```

5.  **Verify Audit Trail:**
    Connect to the PostgreSQL database and query the audit table to confirm a new record was created for the `incidentId` submitted in the previous step.
    ```sql
    SELECT * FROM crisis_audit_log WHERE incident_id = 'a1b2c3d4-e5f6-7890-1234-567890abcdef';
    ```
    A new row should be returned, containing a hash of the input and other metadata.

## 5. Troubleshooting Common Issues

| Issue | Investigation Steps & Resolution |
| --- | --- |
| **Pods in `CrashLoopBackOff` or `ImagePullBackOff`** | 1. Use `kubectl describe pod <pod-name>` to check for events like image pull errors or readiness probe failures.<br>2. For `ImagePullBackOff`, verify image registry credentials and image path/tag.<br>3. For `CrashLoopBackOff`, check pod logs (`kubectl logs <pod-name>`) for application errors, such as a missing environment variable or failed database connection. |
| **API returns `503 Service Unavailable`** | 1. Ensure pods are in a `Running` state and have passed their readiness probes.<br>2. Check the Kubernetes `Service` selector to ensure it correctly targets the application pods.<br>3. Verify that the `Ingress` or `LoadBalancer` is configured correctly and points to the right service. |
| **Messages Not Being Sent** | 1. Check the logs of the distributor worker pods for API errors from external services (e.g., SendGrid `401 Unauthorized`, Twilio `403 Forbidden`).<br>2. Verify that the API keys stored in the Kubernetes secret are correct and have the necessary permissions.<br>3. Check the dashboards of the external services (SendGrid, Twilio) for delivery failures or blocks. |
| **Incorrect AI Disclosure or Compliance Flags** | 1. Verify the `AI_DISCLOSURE_ENABLED`, `GDPR_APPLICABLE_REGIONS`, and `CCPA_APPLICABLE_REGIONS` environment variables in the `ConfigMap`.<br>2. Check the input payload to ensure the `affectedRegions` field is correct.<br>3. Review application logs for any warnings related to the compliance module. |
| **Audit Trail Records Missing** | 1. Confirm the application pods have network connectivity to the PostgreSQL database.<br>2. Verify the `DATABASE_URL` in the Kubernetes secret is correct.<br>3. Check application logs for any database connection or write errors (e.g., permission denied, schema mismatch).<br>4. Ensure the database migration job completed successfully. |
