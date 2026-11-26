# Imagen base oficial de Node.js
FROM node:20-alpine

# Directorio de trabajo en el contenedor
WORKDIR /app

# Copiar archivos de definicion de paquetes
COPY package*.json ./

# Instalar dependencias
RUN npm install

# Copiar el codigo fuente del frontend
COPY . .

# Exponer el puerto de Vite
EXPOSE 5173

# Arrancar el servidor en modo desarrollo escuchando en todas las interfaces (0.0.0.0)
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
