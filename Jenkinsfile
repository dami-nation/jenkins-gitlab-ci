pipeline {
    agent any

    stages {
        stage('Test room API') {
            steps {
                sh 'python3 -m unittest discover -s tests -v'
            }
        }
    }
}