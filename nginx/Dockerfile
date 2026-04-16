# nginx/Dockerfile
# Imagen ligera de Nginx para actuar como Reverse Proxy
FROM nginx:1.27.0-alpine

# Eliminar configuración por defecto
RUN rm /etc/nginx/conf.d/default.conf

# Copiar configuración personalizada
COPY nginx.conf /etc/nginx/nginx.conf

# Exponer puerto 80
EXPOSE 80

# Comando de ejecución
CMD ["nginx", "-g", "daemon off;"]
