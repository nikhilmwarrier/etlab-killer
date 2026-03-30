FROM node:20-alpine

# Enable pnpm via Node's native corepack
RUN corepack enable pnpm

WORKDIR /app

# Copy package.json and pnpm-lock.yaml (if it exists)
COPY package.json pnpm-lock.yaml* ./

# Install dependencies using pnpm
RUN pnpm install

# The rest of the code is handled by the volume mount in compose.yml
