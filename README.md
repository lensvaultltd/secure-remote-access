# Secure Remote Access Implementation

![Linux](https://img.shields.io/badge/Linux-Ubuntu-orange)
![Security](https://img.shields.io/badge/Security-SSH--Hardening-brightgreen)
![VPN](https://img.shields.io/badge/Network-VPN-blue)

A configuration template and deployment script for establishing secure, enterprise-grade remote access into protected infrastructure.

## Overview
This repository contains scripts and configuration templates to enforce strong security boundaries for remote access. It implements best practices for SSH hardening, host-based firewalls (UFW), and VPN setups.

### Features
- **SSH Hardening:** Disables root login, enforces key-based authentication, and modifies default ports to reduce automated scanning noise.
- **Host-Based Firewall (UFW):** Strict default-deny policy, allowing only required administrative access from trusted IP ranges.
- **Fail2Ban Integration:** Automated banning of IPs that exhibit malicious behavior (e.g., repeated failed SSH attempts).

## Contents
- `secure_ssh_setup.sh`: A shell script to automatically harden the SSH daemon configuration (`sshd_config`) and set up UFW.
- `fail2ban_jail.local`: Configuration template for Fail2Ban to protect SSH.

## Getting Started

### Prerequisites
- A Linux-based system (tested on Ubuntu 20.04/22.04)
- Sudo/root privileges

### Usage
Run the setup script to apply the hardened configurations:
```bash
chmod +x secure_ssh_setup.sh
sudo ./secure_ssh_setup.sh
```

**Note:** Ensure you have your SSH keys properly configured in `~/.ssh/authorized_keys` before running this script, or you may lock yourself out.
