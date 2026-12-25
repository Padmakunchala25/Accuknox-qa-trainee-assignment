# Cow Wisdom Web Server – AccuKnox QA Trainee Assignment

## Project Overview

This project demonstrates the deployment of the Wisecow application using Docker and Kubernetes, with automated CI/CD using GitHub Actions and secure HTTPS communication.

It also includes two Python automation scripts for web server log analysis and application health monitoring.

# Problem 1 – Wisecow Docker and Kubernetes Deployment

## Prerequisites

- Docker Desktop
- Kubernetes
- kubectl
- Git
- GitHub Actions
- TLS certificate and private key

## Application Setup

The Wisecow application displays random fortunes using the `fortune` and `cowsay` utilities.

### How to Run

```bash
./wisecow.sh
```

The application listens on port `4499`.

## Dockerization

A Dockerfile is included to build the Wisecow application image.

### Build Docker Image

```bash
docker build -t wisecow:1.4 .
```

## Kubernetes Deployment

Kubernetes manifests are available in the `k8s/` directory.

- `k8s/deployment.yaml` – Deploys the application.
- `k8s/service.yaml` – Exposes the application using a NodePort service.

### Apply Kubernetes Manifests

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

### Check Deployment

```bash
kubectl get pods
kubectl get services
```

## TLS Configuration

HTTPS communication is enabled using a TLS certificate stored in a Kubernetes Secret named `wisecow-tls`.

The certificate and private key are mounted into the application container.

### Test HTTPS

```bash
curl -k https://localhost:30499
```

Note: The project uses a self-signed certificate for testing. The `-k` option skips certificate verification and should only be used in this test environment.

## GitHub Actions – CI/CD

A GitHub Actions workflow is available at:

`.github/workflows/ci-cd.yml`

The workflow:

1. Checks out the repository.
2. Builds the Docker image.
3. Pushes the image to GitHub Container Registry (GHCR).
4. Deploys the updated image to Kubernetes using a self-hosted Windows runner.

## Problem 1 Verification

- Docker image built successfully.
- Kubernetes deployment and service configured.
- HTTPS endpoint tested successfully.
- GitHub Actions deployment job completed successfully.

# Problem 2 – Python Automation Scripts

Two Python scripts are included to automate web server log analysis and application health monitoring.

## 1. Log File Analyzer

**File:** `scripts/log_analyzer.py`

### Features

- Reads Apache/Nginx access log files.
- Counts total HTTP requests.
- Identifies the number of HTTP 404 errors.
- Displays the five most requested pages.
- Displays the five IP addresses with the most requests.
- Reports invalid log lines.

### How to Run

```bash
python scripts/log_analyzer.py scripts/sample.log
```

### Test Results

- Total requests: 7
- 404 errors: 2
- Most requested page: `/products` (3 requests)
- Most active IP: `192.168.1.10` (4 requests)
- Invalid log lines: 0

## 2. Application Health Checker

**File:** `scripts/health_checker.py`

### Features

- Checks application availability using HTTP/HTTPS requests.
- Checks HTTP response status codes.
- Measures response time.
- Reports application status as UP or DOWN.
- Handles connection errors and request timeouts.
- Supports custom timeout values.

### Test 1 – Application Available

```bash
python scripts/health_checker.py https://localhost:30499 --insecure
```

**Result:**
- HTTP Status Code: 200
- Application Status: UP

### Test 2 – Application Unavailable

```bash
python scripts/health_checker.py http://localhost:9999
```

**Result:**
- Status Code: Unavailable
- Application Status: DOWN

The `--insecure` option is used only for local testing with the self-signed TLS certificate. Certificate verification is enabled by default.

## Problem 2 Test Summary

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Log analysis | 7 requests | Passed |
| 404 error detection | 2 errors | Passed |
| Most requested page | `/products` | Passed |
| Most active IP | `192.168.1.10` | Passed |
| Application available | UP (HTTP 200) | Passed |
| Application unavailable | DOWN | Passed |

## Python Environment

- Python version: 3.14.11
- Dependencies: Python standard library
- No external Python packages required.

## Project Structure

```text
wisecow/
│
├── Dockerfile
├── wisecow.sh
├── handle_request.sh
├── README.md
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── scripts/
│   ├── log_analyzer.py
│   ├── sample.log
│   └── health_checker.py
│
└── .github/
    └── workflows/
        └── ci-cd.yml
```

## Conclusion

This project demonstrates containerization, Kubernetes deployment, HTTPS configuration, CI/CD automation, web server log analysis, and application health monitoring.
