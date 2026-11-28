FROM nginxinc/nginx-unprivileged:1.27-alpine
COPY --chown=nginx:nginx index.html /usr/share/nginx/html/index.html
EXPOSE 8080
USER 101
