
FROM nginx:stable-alpine

COPY index.html /usr/share/nginx/html/index.html
COPY Style.css /usr/share/nginx/html/Style.css

EXPOSE 80
