#### CloudFlix – CI/CD Deployment Project (Inspired by Netflix) ####

CloudFlix is a simplified, DevOps-focused streaming service deployment project inspired by the architecture principles behind Netflix.

This is NOT a replica of Netflix’s production architecture.
It is a learning-oriented implementation designed to demonstrate CI/CD, automation, and containerized deployment workflows.

The primary focus of this project is deployment automation — not building a full streaming platform.

# Project Objective

To design and implement an automated CI/CD pipeline that:

Builds a containerized Python application

Deploys it to a remote server

Replaces the running version automatically

Eliminates manual deployment steps

# Architecture Overview
Developer → GitHub → Jenkins → Ansible → Docker (Remote VM) → Running Application → User
Infrastructure Setup

VM1 (Control Node)

Jenkins

Ansible

VM2 (Target Node)

Docker

Runs the application container

# Deployment Workflow

Developer pushes code to GitHub.

Jenkins detects changes and triggers the pipeline.

Jenkins executes the Ansible playbook.

Ansible connects to the target VM via SSH.

Docker image is rebuilt on the target node.

Existing container is stopped and removed.

New container is started with updated code.

Application becomes live.

This follows a recreate deployment strategy.

# Application Details

Built with Flask

Containerized using Docker

Serves:

Movie API endpoint

Static video file

Exposed on port 3001

# Tech Stack

Python (Flask)

Docker

Jenkins

Ansible

Linux (VM-based environment)

GitHub
