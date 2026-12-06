# Jenkins LTS (Java 21) + cliente Docker con buildx y compose + plugins preinstalados
FROM jenkins/jenkins:lts-jdk21
USER root
COPY --from=docker:cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker:cli /usr/local/libexec/docker/cli-plugins/ /usr/local/libexec/docker/cli-plugins/
USER jenkins
COPY plugins.txt /usr/share/jenkins/ref/plugins.txt
RUN jenkins-plugin-cli --plugin-file /usr/share/jenkins/ref/plugins.txt
COPY jenkins.yaml /usr/share/jenkins/ref/casc/jenkins.yaml
# El repositorio montado en /repo-local (plan B) pertenece a otro usuario
RUN git config --global --add safe.directory '*'
ENV CASC_JENKINS_CONFIG=/var/jenkins_home/casc/jenkins.yaml
