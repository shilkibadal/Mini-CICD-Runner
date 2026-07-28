# 🚀 Mini CI/CD Runner

A lightweight **Continuous Integration and Continuous Deployment (CI/CD) automation tool** built using **Python, Docker, YAML, and FastAPI**.

This project simulates the basic workflow of popular DevOps tools like **Jenkins, GitHub Actions, and GitLab CI** by automatically executing pipelines, building Docker images, generating reports, and monitoring build history.

---

# 📌 Project Overview

In real software development, developers frequently push code changes. A CI/CD system automatically:

1. Checks the source code
2. Runs required commands
3. Builds applications
4. Creates deployment artifacts
5. Generates build reports
6. Tracks success and failure history

This project implements a simplified version of that workflow.

---

# ✨ Features

## 🔹 Pipeline Automation
- YAML-based pipeline configuration
- Execute multiple automated steps
- Custom command execution

## 🔹 Git Integration
- Detect repository changes
- Check Git status before pipeline execution

## 🔹 Docker Integration
- Automatically build Docker images
- Validate Docker environment
- Create container-ready applications

## 🔹 Build Monitoring
- Real-time terminal dashboard
- Colored success/failure status
- Build execution time tracking

## 🔹 Logging System
- Store pipeline execution logs
- Generate build reports
- Maintain build history

## 🔹 Web Dashboard
- Browser-based CI/CD monitoring
- View previous builds
- Display build status and duration

---

# 🏗️ System Architecture
