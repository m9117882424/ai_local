FROM node:22-bookworm
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-venv git curl jq build-essential ca-certificates \
    && rm -rf /var/lib/apt/lists/*
RUN npm install -g typescript tsx @qwen-code/qwen-code@latest \
    && npx -y playwright@latest install --with-deps chromium
WORKDIR /workspaces
CMD ["sleep", "infinity"]
