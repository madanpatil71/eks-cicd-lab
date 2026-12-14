pipeline {
  agent any

  parameters {
    booleanParam(name: 'DEPLOY', defaultValue: false,
                 description: 'Deploy to EKS (turn on after the cluster exists)')
  }

  environment {
    AWS_REGION = 'ap-south-1'
    ECR_REPO   = "${env.AWS_ACCOUNT_ID}.dkr.ecr.ap-south-1.amazonaws.com/madan-lab/web"
    VALUES_S3  = 's3://madan-count-demo/eks-lab/values-prod.yaml'
    CLUSTER    = 'madan-lab'
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
        script { env.TAG = sh(script: 'git rev-parse --short HEAD', returnStdout: true).trim() }
      }
    }

    stage('Build image') {
      steps { sh 'docker build -t $ECR_REPO:$TAG .' }
    }

    stage('Push to ECR') {
      steps {
        sh '''
          aws ecr get-login-password --region $AWS_REGION | \
            docker login --username AWS --password-stdin ${ECR_REPO%%/*}
          docker push $ECR_REPO:$TAG
        '''
      }
    }

    stage('Deploy to EKS') {
      when { expression { params.DEPLOY } }
      steps {
        sh '''
          aws s3 cp $VALUES_S3 values-prod.yaml
          aws eks update-kubeconfig --name $CLUSTER --region $AWS_REGION
          helm upgrade --install web helm/web \
            -f values-prod.yaml \
            --set image.repository=$ECR_REPO \
            --set image.tag=$TAG \
            --set appVersion=$TAG \
            --wait --timeout 5m
        '''
      }
    }
  }

  post {
    always { sh 'docker image prune -f || true' }
  }
}
