pipeline {
    // Runs directly on the Jenkins machine (no Docker needed).
    // Requires Python 3.9+ installed on that machine and on PATH.
    agent any

    options {
        timestamps()
        timeout(time: 30, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    parameters {
        choice(name: 'BROWSER', choices: ['chromium', 'firefox', 'webkit'], description: 'Browser to run tests on')
    }

    environment {
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
        PYTHONUNBUFFERED = '1'
    }

    stages {
        stage('Install dependencies') {
            steps {
                script {
                    if (isUnix()) {
                        sh """
                            python3 -m venv .venv
                            . .venv/bin/activate
                            pip install -r requirements.txt
                            playwright install --with-deps ${params.BROWSER}
                        """
                    } else {
                        bat """
                            python -m venv .venv
                            call .venv\\Scripts\\activate.bat
                            pip install -r requirements.txt
                            playwright install ${params.BROWSER}
                        """
                    }
                }
            }
        }

        stage('Run Playwright tests') {
            steps {
                script {
                    def pytestArgs = "tests --browser ${params.BROWSER} " +
                                     "--tracing retain-on-failure --screenshot only-on-failure " +
                                     "--video retain-on-failure --output test-results " +
                                     "--junitxml=reports/junit.xml -v"
                    if (isUnix()) {
                        sh """
                            . .venv/bin/activate
                            pytest ${pytestArgs}
                        """
                    } else {
                        bat """
                            call .venv\\Scripts\\activate.bat
                            pytest ${pytestArgs}
                        """
                    }
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'
            archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
        }
    }
}
