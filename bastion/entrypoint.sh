#!/bin/bash
# Start Fail2Ban
service fail2ban start
# Start SSH Daemon securely
/usr/sbin/sshd -D -e
