pipeline {
    // Official Playwright image: Python + Chromium/Firefox/WebKit + all OS deps preinstalled.
    // Keep this tag in sync with the playwright version in requirements.txt.
    agent {
        docker {
            image 'mcr.microsoft.com/playwright/python:v1.49.1-noble'
            args  '--ipc=host -u root'   // --ipc=host avoids Chromium crashes from small /dev/shm
        }
    }

    options {
        timestamps()
        timeout(time: 20, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    parameters {
        choice(name: 'BROWSER', choices: ['chromium', 'firefox', 'webkit'], description: 'Browser to run tests on')
        booleanParam(name: 'HEADED', defaultValue: false, description: 'Run headed (needs a display; leave off in CI)')
    }

    environment {
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
        PYTHONUNBUFFERED = '1'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''
                    python -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Playwright tests') {
            steps {
                script {
                    def headedFlag = params.HEADED ? '--headed' : ''
                    sh """
                        . .venv/bin/activate
                        mkdir -p reports
                        pytest tests/ \\
                            --browser ${params.BROWSER} ${headedFlag} \\
                            --tracing retain-on-failure \\
                            --screenshot only-on-failure \\
                            --video retain-on-failure \\
                            --output test-results \\
                            --junitxml=reports/junit.xml \\
                            -v
                    """
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'
            archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
        }
        cleanup {
            cleanWs()
        }
    }
}
