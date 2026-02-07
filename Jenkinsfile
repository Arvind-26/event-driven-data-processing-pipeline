pipeline {
    agent any

    environment {
        AWS_REGION = "us-east-1"
        TF_DIR = "terraform"
        LAMBDA_DIR = "lambda"
    }

    stages {

        stage('Checkout Code') {
            steps {
                script {
                }
            }
        }

        stage('Prepare Lambda Packages') {
            steps {
                sh '''
                cd ${LAMBDA_DIR}
                zip -r processor.zip processor.py
                zip -r reporter.zip reporter.py
                '''
            }
        }

        stage('Terraform Init') {
            steps {
                sh '''
                cd ${TF_DIR}
                terraform init
                '''
            }
        }

        stage('Terraform Validate') {
            steps {
                sh '''
                cd ${TF_DIR}
                terraform validate
                '''
            }
        }

        stage('Terraform Plan') {
            steps {
                echo "Planning infrastructure changes..."
                sh '''
                cd ${TF_DIR}
                terraform plan
                '''
            }
        }

        stage('Terraform Apply') {
            steps {
                sh '''
                cd ${TF_DIR}
                terraform apply -auto-approve
                '''
            }
        }
    }

    post {
        success {
            echo "✅ Deployment completed successfully!"
        }
        failure {
            echo "❌ Deployment failed. Check logs."
        }
    }
}
