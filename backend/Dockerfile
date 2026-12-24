# Multi-stage build for optimal size and security

# Stage 1: Build
# Use nightly with Debian Bookworm base to match runtime GLIBC version
FROM rustlang/rust:nightly-bookworm-slim@sha256:9445549631bb1364546b083f36ed99e578c340706a56e6d42023099e09808c54 as builder

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y \
    pkg-config \
    libssl-dev \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy manifests
COPY Cargo.toml Cargo.lock ./

# Copy source code
COPY src ./src
COPY migrations ./migrations
COPY tests ./tests
COPY benches ./benches
COPY .sqlx ./.sqlx

# Set SQLx offline mode for Docker builds
ENV SQLX_OFFLINE=true

# Build for release
RUN cargo build --release

# Stage 2: Runtime
FROM debian:bookworm-slim@sha256:8fc23199a66929a35c183c2592c022cd5a99f07fd512fc0e1b9cee4b7329fe2c

WORKDIR /app

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    ca-certificates \
    libssl3 \
    libpq5 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy binary from builder
COPY --from=builder /app/target/release/koprogo-api /app/koprogo-api
COPY --from=builder /app/migrations /app/migrations

# Create non-root user
RUN useradd -m -u 1000 koprogo && \
    chown -R koprogo:koprogo /app

USER koprogo

EXPOSE 8080

CMD ["/app/koprogo-api"]
