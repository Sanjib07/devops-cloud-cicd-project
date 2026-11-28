
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    environment {
        DOCKER_EXE = 'C:\\Users\\SANDESH\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe'
    }

    stages {

        // 1. Download source code from GitHub
        stage('Checkout Code') {
            steps {
                checkout scm
                echo 'Source code downloaded successfully!'
            }
        }

        // 2. Check Python installation
        stage('Check Python') {
            steps {
                bat 'python --version'
                bat 'python -m pip --version'
            }
        }

        // 3. Install application dependencies
        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        // 4. Run automated Python tests
        stage('Run Python Tests') {
            steps {
                bat 'python -m pytest -v'
            }
        }

        // 5. Verify Docker availability
        stage('Check Docker') {
            steps {
                bat '"%DOCKER_EXE%" version'
            }
        }

        // 6. Build Docker image
        stage('Build Docker Image') {
            steps {
                bat '"%DOCKER_EXE%" build -t devops-cloud-app:%BUILD_NUMBER% .'
            }
        }

        // 7. Publish Docker image to Docker Hub
        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    bat '''
                        @echo off

                        echo Logging in to Docker Hub...

                        powershell.exe -NoProfile -NonInteractive -Command "$env:DOCKER_TOKEN | & $env:DOCKER_EXE login --username $env:DOCKER_USER --password-stdin"

                        if errorlevel 1 exit /b 1

                        echo Tagging Docker image...

                        "%DOCKER_EXE%" tag devops-cloud-app:%BUILD_NUMBER% %DOCKER_USER%/devops-cloud-app:jenkins-%BUILD_NUMBER%

                        if errorlevel 1 (
                            "%DOCKER_EXE%" logout
                            exit /b 1
                        )

                        echo Pushing Docker image to Docker Hub...

                        "%DOCKER_EXE%" push %DOCKER_USER%/devops-cloud-app:jenkins-%BUILD_NUMBER%

                        set "PUSH_EXIT=%ERRORLEVEL%"

                        echo Logging out from Docker Hub...

                        "%DOCKER_EXE%" logout

                        exit /b %PUSH_EXIT%
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Application tested, Docker image built and published!'
        }

        failure {
            echo 'FAILURE: Pipeline execution failed. Check Console Output.'
        }

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}
