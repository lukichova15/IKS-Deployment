FROM node:18

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .

# Змінні середовища
ENV PORT=3001
ENV APP_VERSION=2.0
ENV APP_NAME="My Custom Node.js App"

# Новий порт
EXPOSE 3001

CMD ["npm", "start"]
