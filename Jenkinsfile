// Pipeline de la Entrega proyecto 2: construye y prueba los contenedores de la Entrega 1 (api + cliente)
pipeline {
  agent any
  triggers {
    // Jenkins revisa GitHub cada ~2 min y lanza el build si hay commits nuevos (sin "Construir ahora")
    pollSCM('H/2 * * * *')
  }
  environment {
    // Proyecto propio: el down -v del pipeline no toca el volumen del stack local de desarrollo
    COMPOSE_PROJECT_NAME = 'consulta-ci'
  }
  options {
    buildDiscarder(logRotator(numToKeepStr: '20'))
    timeout(time: 15, unit: 'MINUTES')
    disableConcurrentBuilds()   // container_name y puerto 8000 son fijos: un build a la vez
  }
  stages {
    stage('Preparar') {
      steps {
        sh '''
          cp .env.example .env
          docker version --format 'Docker {{.Server.Version}}'
          docker compose version
          docker compose config --quiet
          mkdir -p reportes
        '''
      }
    }
    stage('Construir imágenes') {
      steps {
        sh 'docker compose build'
      }
    }
    stage('Levantar servicios') {
      steps {
        // --wait espera a que el healthcheck de la api esté "healthy"
        sh '''
          docker compose up -d --wait
          docker compose ps
        '''
      }
    }
    stage('Probar comunicación') {
      steps {
        sh '''
          set -e
          echo "== 1. cliente -> api: health"
          docker compose exec -T cliente python client.py health | tee reportes/health.json
          grep -q '"ok"' reportes/health.json

          echo "== 2. cliente -> api: create (POST /items)"
          docker compose exec -T cliente python client.py create "Jenkins" "Build ${BUILD_NUMBER}" | tee reportes/create.json
          ID=$(docker compose exec -T cliente python -c "import sys, json; print(json.load(sys.stdin)['id'])" < reportes/create.json)

          echo "== 3. cliente -> api: get ${ID} (ida y vuelta)"
          docker compose exec -T cliente python client.py get "$ID" | tee reportes/get.json
          grep -q "Build ${BUILD_NUMBER}" reportes/get.json

          echo "== 4. Los dos contenedores están en red_consulta"
          docker network inspect red_consulta --format '{{range .Containers}}{{.Name}} {{end}}' | tee reportes/red.txt
          grep -q consulta-api reportes/red.txt
          grep -q consulta-cliente reportes/red.txt

          echo "Comunicación api <-> cliente verificada" | tee reportes/resultado.txt
        '''
      }
    }
  }
  post {
    failure {
      sh 'docker compose logs --no-color > reportes/logs.txt 2>&1 || true'
      echo 'El pipeline falló: revisa la etapa en rojo y reportes/logs.txt'
    }
    always {
      archiveArtifacts artifacts: 'reportes/**', allowEmptyArchive: true
      sh 'docker compose down -v --remove-orphans || true'
    }
    success {
      echo "Build ${env.BUILD_NUMBER} OK: api y cliente construidos y comunicándose"
    }
  }
}
