pipeline {
    agent any // run this pipeline on any available Jenkins worker

    environment {
        AWS_REGION = 'us-east-1'
        ECR_REPO = 'my-repo'
        IMAGE_TAG = 'latest'
    }

    stages {
        stage('Cloning Github repo to Jenkins') {
            steps {
                script {
                    echo 'Cloning Github repo to Jenkins............'
                    checkout scmGit(branches: [[name: '*/main']], extensions: [], userRemoteConfigs: [[credentialsId: 'github-token', url: 'https://github.com/tegbetobi/Sports_Travel_AI_Agent_V2.git']])
                }
            }
        }

        stage('Build and Push Docker Image to ECR') {
            steps {
                withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-token']]) {
                    script {
                        def accountId = sh(script: "aws sts get-caller-identity --query Account --output text", returnStdout: true).trim()
                        def ecrUrl = "${accountId}.dkr.ecr.${env.AWS_REGION}.amazonaws.com/${env.ECR_REPO}"

                        // Shell block:
                        // 1. log Docker into Amazon ECR (get the ECR password and pipe it to docker login)
                        // 2. build the Dockerfile in the current directory
                        // 3. tag the image with the full ECR URL, so Docker knows where to push it
                        // 4. push the image to ECR
                        sh """
                        aws ecr get-login-password --region ${AWS_REGION} | docker login --username AWS --password-stdin ${ecrUrl}
                        docker build -t ${env.ECR_REPO}:${IMAGE_TAG} .
                        docker tag ${env.ECR_REPO}:${IMAGE_TAG} ${ecrUrl}:${IMAGE_TAG}
                        docker push ${ecrUrl}:${IMAGE_TAG}
                        """
                    }
                }
            }
        }

        // Fargate means AWS runs the containers without you managing servers
        stage('Deploy to ECS Fargate') {
            steps {
                withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-token']]) {
                    script {
                        // This tells ECS to redeploy your service.
                        // --cluster: the cluster is where your ECS service runs
                        // --service: the service manages your running Fargate tasks and keeps
                        //            the desired number of containers/tasks running
                        // --force-new-deployment: restart the tasks and pull the image again
                        sh """
                        aws ecs update-service \
                        --cluster multi-ai-agent-cluster \
                        --service multi-ai-agent-def-service-fcy9oe0b \
                        --force-new-deployment \
                        --region ${AWS_REGION}
                        """
                    }
                }
            }
        }
    }
}

/*
This file automates the CI/CD deployment of Sports Travel Agent. It tells Jenkins to
1. clone your GitHub repository,
2. build your Docker image, push it to Amazon ECR,
3. and then trigger a new deployment on ECS Fargate.

Dockerfile
   ↓
Defines how to package the app

Jenkinsfile
   ↓
Builds the Docker image and deploys it

custom_jenkins/Dockerfile
   ↓
Creates Jenkins environment with Docker and AWS CLI installed


Why do you push the Docker image to ECR?
ECR is the container registry used by AWS. ECS Fargate needs a
place to pull the Docker image from, so Jenkins pushes the built image to ECR before triggering deployment.


What does --force-new-deployment do in ECS?
It tells ECS to restart the service tasks and pull the image again. This is useful when using the
latest image tag because the task definition may not change even though a new image was pushed.
*/
