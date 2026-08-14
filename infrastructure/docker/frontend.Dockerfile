FROM node:20-alpine

WORKDIR /app

# We are using this for local development server via docker-compose
# For production, we would build the static files and serve with nginx

CMD ["npm", "start", "--", "--host", "0.0.0.0", "--poll", "2000"]
