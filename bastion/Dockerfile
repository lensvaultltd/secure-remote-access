FROM ubuntu:22.04

# Avoid prompts during apt
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    openssh-server \
    fail2ban \
    libpam-google-authenticator \
    iptables \
    && rm -rf /var/lib/apt/lists/*

# Setup SSH Directory
RUN mkdir /var/run/sshd

# Apply Hardened SSH Config
COPY sshd_config /etc/ssh/sshd_config
COPY pam_sshd /etc/pam.d/sshd

# Setup Fail2Ban
COPY jail.local /etc/fail2ban/jail.local

# Add a test user
RUN useradd -ms /bin/bash admin && \
    mkdir /home/admin/.ssh && \
    chown admin:admin /home/admin/.ssh

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

CMD ["/entrypoint.sh"]
