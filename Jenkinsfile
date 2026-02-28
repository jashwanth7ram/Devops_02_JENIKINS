pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo '>>> Step 1: Pulling code from GitHub...'
                checkout scm
            }
        }

        stage('Compile') {
            steps {
                echo '>>> Step 2: Compiling Calculator.java...'
                script {
                    def result = sh(script: 'javac Calculator.java', returnStatus: true)
                    if (result != 0) {
                        error('COMPILATION FAILED! Stopping build.')
                    }
                }
                echo '>>> Compilation Successful!'
            }
        }

        stage('Run') {
            steps {
                echo '>>> Step 3: Running Calculator program...'
                sh '''
                    echo "10
+
5" | java Calculator
                '''
            }
        }

        stage('Archive') {
            steps {
                echo '>>> Step 4: Saving .class file as artifact...'
                archiveArtifacts artifacts: '*.class', fingerprint: true
            }
        }
    }

    post {
        success {
            echo '>>> BUILD SUCCESSFUL! ✅'
        }
        failure {
            echo '>>> BUILD FAILED! ❌ Check logs above.'
        }
    }
}
```

---

# PART 2: Push to GitHub

## Step 5: Create a GitHub Repository
```
1. Go to https://github.com
2. Click "+" → "New Repository"
3. Name it: calculator-jenkins
4. Keep it Public
5. Click "Create Repository"
