# ============================================================
# Frontend "Dual Core" Dockerfile — Angular 21 + SSR
# Multi-stage: base → dev (hot-reload) → build → prod (Nginx)
# ============================================================

# ---------- Stage 0: base node ----------
FROM node:20.18.0-alpine AS base
WORKDIR /app
COPY package*.json ./
RUN npm ci

# ---------- Stage 1: dev (hot-reload con ng serve) ----------
FROM base AS dev
COPY . .
EXPOSE 4200
CMD ["npm", "run", "start", "--", "--host", "0.0.0.0", "--port", "4200"]

# ---------- Stage 2: build (compilación de producción) ----------
FROM base AS build
COPY . .
RUN npm run build

# ---------- Stage 3: prod (Nginx sirve los archivos estáticos) ----------
FROM nginx:1.27-alpine AS prod
COPY --from=build /app/dist/broken-tunes-front/browser /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
