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
    skipDefaultCheckout(true)   // el checkout se hace en la etapa Checkout
    disableConcurrentBuilds()   // container_name y puerto 8000 son fijos: un build a la vez
  }
  stages {
    stage('Checkout') {
      steps {
        checkout scm
        sh 'git log -1 --pretty="Commit %h de %an: %s"'
      }
    }
    stage('Build') {
      steps {
        // Construye las imágenes de los dos servicios de la Entrega 1: api y cliente
        sh '''
          cp .env.example .env
          docker version --format 'Docker {{.Server.Version}}'
          docker compose version
          docker compose config --quiet
          docker compose build
          docker image ls --filter reference='consulta-ci-*'
        '''
      }
    }
    stage('Test') {
      steps {
        // Levanta el compose (--wait espera el healthcheck de la api) y prueba cliente -> api por nombre de servicio
        sh '''
          set -e
          mkdir -p reportes
          docker compose up -d --wait
          docker compose ps

          echo "== 0. pytest dentro del cliente (reporte JUnit)"
          docker compose cp client/test_cliente.py cliente:/app/test_cliente.py
          FALLO=0
          docker compose exec -T cliente sh -c "pip install -q --root-user-action=ignore pytest && python -m pytest -v --junitxml=/tmp/junit.xml" || FALLO=1
          docker compose cp cliente:/tmp/junit.xml reportes/junit.xml || true
          [ "$FALLO" = 0 ]

          echo "== 1. cliente -> http://api:8000/health"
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
    success {
      echo "Build ${env.BUILD_NUMBER} OK: api y cliente construidos y comunicándose"
    }
    failure {
      sh 'mkdir -p reportes; docker compose logs --no-color > reportes/logs.txt 2>&1 || true'
      echo 'El pipeline falló: revisa la etapa en rojo y reportes/logs.txt'
    }
    cleanup {
      // cleanup corre de último: primero se guardan los reportes y luego se apaga el compose
      junit testResults: 'reportes/junit.xml', allowEmptyResults: true
      archiveArtifacts artifacts: 'reportes/**', allowEmptyArchive: true
      sh 'docker compose down -v --remove-orphans || true'
    }
  }
}
