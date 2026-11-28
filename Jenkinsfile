pipeline {
    agent any
    environment {
    DOCKER_EXE = 'C:\\Users\\SANDESH\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe'
}

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
                echo 'Source code downloaded successfully.'
            }
        }

        stage('Check Python') {
            steps {
                bat 'python --version'
                bat 'python -m pip --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Python Tests') {
            steps {
                bat 'python -m pytest -v'
            }
        }

        stage('Check Docker') {
            steps {
                bat '"%DOCKER_EXE%" version'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"%DOCKER_EXE%" build -t devops-cloud-app:%BUILD_NUMBER% .'
            }
        }
    }

    post {
        success {
            echo 'CI pipeline and Docker image build completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Please check the Console Output.'
        }
    }
}