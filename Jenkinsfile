pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                git branch: 'develop', url: 'https://github.com/yourusername/pcproject123.git'
            }
        }
        stage('Build') {
            steps {
                echo 'Building the application...'
            }
        }
        stage('Test') {
            steps {
                echo 'Running tests...'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Deploying application...'
            }
        }
    }
}
