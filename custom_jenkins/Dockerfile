# Use the Jenkins image as the base image
FROM jenkins/jenkins:lts

# Switch to root user to install dependencies
# USER root = give the Docker build permission to install system packages
USER root


# Install Docker Engine using Debian repository
# apt-get is the package manager.
# apt-get update gets the latest list of available packages from Debian repositories.
# The && \ means continue to the next command only if this command succeeds.
#
# ca-certificates = allows secure HTTPS connections
# curl            = downloads files from URLs
# gnupg           = handles GPG keys for package verification
# lsb-release     = detects Debian version/codename
#
# The "echo ... > /etc/apt/sources.list.d/docker.list" step adds Docker's official Debian repository to APT.
# This tells the system: when installing Docker packages, use Docker's official repository.
#
# After adding the Docker repository, the package list must be updated again (second apt-get update).
# This allows APT to discover Docker packages from the new repository.
RUN apt-get update -y && \
    apt-get install -y ca-certificates curl gnupg lsb-release && \
    install -m 0755 -d /etc/apt/keyrings && \
    curl -fsSL https://download.docker.com/linux/debian/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg && \
    chmod a+r /etc/apt/keyrings/docker.gpg && \
    echo \
      "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
      https://download.docker.com/linux/debian \
      $(lsb_release -cs) stable" \
      > /etc/apt/sources.list.d/docker.list && \
    apt-get update -y && \
    apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin && \
    apt-get clean


# Install AWS CLI v2
RUN curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" && \
    unzip awscliv2.zip && \
    ./aws/install && \
    rm -rf awscliv2.zip aws


# Add jenkins user to docker group
# This allows Jenkins pipelines to use Docker.
RUN groupadd -f docker && usermod -aG docker jenkins

# Create the Docker directory and volume for DinD
# The VOLUME declares it as a volume to store images and containers
RUN mkdir -p /var/lib/docker
VOLUME /var/lib/docker

# Switch back to USER jenkins
USER jenkins


# This file creates a custom Jenkins image with extra tools installed.
#
# The default Jenkins image gives you Jenkins, but your CI/CD pipeline also needs tools like:
# Docker, Docker Compose, AWS CLI
#
# This allows Jenkins to clone your Sports Travel Agent project,
# install dependencies, build Docker images, push images to AWS/ECR
#
# EC2 instance
#    ↓
# Docker installed on EC2
#    ↓
# Build custom Jenkins image from this Dockerfile
#    ↓
# Run Jenkins container
#    ↓
# Jenkins executes CI/CD pipeline
#    ↓
# Pipeline builds/tests/deploys Sports Travel Agent
#
# An image is the template e.g. custom jenkins image
# A container is a running instance of that image, e.g. jenkins running on EC2
