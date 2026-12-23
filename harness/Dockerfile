# Outils Rust des gates (harness/commun.sh). Versions et empreintes figées :
# un même commit rend le même verdict partout.
FROM rust:1.100.0-bookworm@sha256:75d26c23c24cc6ea1cdabf0714a6bff8fd7bf3248716043fd7ae86dac7f41b94

RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq-dev libssl-dev mold pkg-config \
    && rm -rf /var/lib/apt/lists/*
RUN rustup component add clippy rustfmt

ARG AUDIT=cargo-audit-x86_64-unknown-linux-musl-v0.23.0
ARG AUDIT_SHA256=4f01c74ed84b2dffd0b1d37012a62cdf2a92c96e25bdf8eec7fcc0d4d3eb7811
RUN curl -fsSLo /tmp/audit.tgz "https://github.com/rustsec/rustsec/releases/download/cargo-audit%2Fv0.23.0/${AUDIT}.tgz" \
    && echo "${AUDIT_SHA256}  /tmp/audit.tgz" | sha256sum -c - \
    && tar -xzf /tmp/audit.tgz -C /usr/local/bin --strip-components=1 "${AUDIT}/cargo-audit" \
    && rm /tmp/audit.tgz

ENV RUSTFLAGS="-C link-arg=-fuse-ld=mold"
