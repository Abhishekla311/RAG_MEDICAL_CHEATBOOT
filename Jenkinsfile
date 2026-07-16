pipeline { 
    agent any 
    stages { 
        stage('Clone GitHub Repo') { 
            steps { 
                script { 
                    echo 'Cloning GitHub repo to Jenkins...' 
                    checkout scmGit(
                        branches: [[name: '*/main']], 
                        extensions: [], 
                        userRemoteConfigs: [[
                            credentialsId: 'github-token', // अपना सही क्रेडेंशियल ID यहाँ डालें
                            url: 'https://github.com/Abhishekla311/RAG_MEDICAL_CHEATBOOT.git'
                        ]]
                    ) 
                } 
            } 
        } 
    } 
}
