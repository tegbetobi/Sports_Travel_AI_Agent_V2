pipeline{
    agent any # run this pipeline on any available Jenkins worker

    environment {
        AWS_REGION = 'us-east-1'
        ECR_REPO = 'my-repo'
        IMAGE_TAG = 'latest'
	}

    stages{
        stage('Cloning Github repo to Jenkins'){
            steps{
                script{
                    echo 'Cloning Github repo to Jenkins............'
                    checkout scmGit(branches: [[name: '*/main']], extensions: [], userRemoteConfigs: [[credentialsId: 'github-token', url: 'https://github.com/tegbetobi/Multi-AI-Agent-Project.git']])
                }
            }
        }


    stage('Build and Push Docker Image to ECR') {
            steps {
                withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-token']]) {
                    script {
                        def accountId = sh(script: "aws sts get-caller-identity --query Account --output text", returnStdout: true).trim()
                        def ecrUrl = "${accountId}.dkr.ecr.${env.AWS_REGION}.amazonaws.com/${env.ECR_REPO}"

    #shell block        sh """ 
                        aws ecr get-login-password --region ${AWS_REGION} | docker login --username AWS --password-stdin ${ecrUrl}
    # This logs Docker into Amazon ECR, gets the ECR password and pipes it to docker 
                        docker build -t ${env.ECR_REPO}:${IMAGE_TAG} . #build the dockerfile that is located in the current dir
                        docker tag ${env.ECR_REPO}:${IMAGE_TAG} ${ecrUrl}:${IMAGE_TAG} #docker needs full ecr url so to know where to push
                        docker push ${ecrUrl}:${IMAGE_TAG}
                        """
                    }
                }
            }
        }

    stage('Deploy to ECS Fargate') { # Fargate means AWS runs the containers without you managing servers
            steps {
                withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-token']]) {
                    script { #This tells ECS to redeploy your service.
                        sh """
                        aws ecs update-service \
                        --cluster multi-ai-agent-cluster \ # cluster is where yoyr ECS runs
                        --service multi-ai-agent-def-service-fcy9oe0b  \ #service manages your running Fargate tasks. It ensures desired no of 
                        --force-new-deployment \                           # containers/tasks are running
                        --region ${AWS_REGION}
                        """
                    }
                }
            }
        }
        
    }
}

'''
This file automates the CI/CD deployment of your Sports Travel Agent / Multi-AI-Agent project. It tells Jenkins to 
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


'''