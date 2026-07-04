#!/bin/bash
# Secure SSH & Firewall Setup Script
# Author: Fatima Umar

echo "[+] Starting Secure Remote Access Setup..."

# 1. Harden SSH Configuration
SSHD_CONFIG="/etc/ssh/sshd_config"

echo "[-] Backing up original sshd_config..."
cp $SSHD_CONFIG $SSHD_CONFIG.bak

echo "[-] Disabling Root Login..."
sed -i 's/^#PermitRootLogin.*/PermitRootLogin no/' $SSHD_CONFIG
sed -i 's/^PermitRootLogin.*/PermitRootLogin no/' $SSHD_CONFIG

echo "[-] Enforcing Key-Based Authentication (Disabling Passwords)..."
sed -i 's/^#PasswordAuthentication.*/PasswordAuthentication no/' $SSHD_CONFIG
sed -i 's/^PasswordAuthentication.*/PasswordAuthentication no/' $SSHD_CONFIG

echo "[-] Restarting SSH Service..."
systemctl restart sshd

# 2. Setup UFW (Uncomplicated Firewall)
echo "[-] Configuring UFW Firewall..."

# Default policies
ufw default deny incoming
ufw default allow outgoing

# Allow specific connections (Customize as needed)
# Allow SSH only from specific trusted IP/Subnet (Example: 192.168.1.0/24)
# ufw allow from 192.168.1.0/24 to any port 22

# For demonstration, allowing SSH globally but we rely on key-auth
ufw allow OpenSSH

# Enable UFW
echo "y" | ufw enable
echo "[+] UFW Status:"
ufw status verbose

echo "[+] Secure Remote Access Setup Complete!"
