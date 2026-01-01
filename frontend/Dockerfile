# 1. Use Node.js image
FROM node:18-alpine

# 2. Set working directory
WORKDIR /app

# 3. Copy package files first
COPY package.json package-lock.json ./

# 4. Install dependencies
RUN npm install

# 5. Copy the rest of the frontend code
COPY . .

# 6. Expose the standard Vite port
EXPOSE 5173

# 7. Start the server ensuring it listens on all network interfaces
CMD ["npm", "run", "dev", "--", "--host"]