#!/usr/bin/env bash
set -euo pipefail

# Optional SSH setup (never uses a hardcoded default password)
if [[ -n "${SSH_AUTHORIZED_KEYS:-}" ]]; then
    mkdir -p /root/.ssh
    chmod 700 /root/.ssh
    printf '%s\n' "${SSH_AUTHORIZED_KEYS}" > /root/.ssh/authorized_keys
    chmod 600 /root/.ssh/authorized_keys
    service ssh start || /usr/sbin/sshd
elif [[ -n "${SSH_ROOT_PASSWORD:-}" ]]; then
    printf 'root:%s\n' "${SSH_ROOT_PASSWORD}" | chpasswd
    sed -i 's/^PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config
    sed -i 's/^PermitRootLogin.*/PermitRootLogin yes/' /etc/ssh/sshd_config
    service ssh start || /usr/sbin/sshd
fi

if [[ "${AZURE_FUNCTIONS_HOST:-false}" == "true" ]]; then
    exec /opt/startup/start_nonappservice.sh
fi

cd /home/site/wwwroot
python3 app_consumer.py &
CONSUMER_PID=$!

trap 'kill "${CONSUMER_PID}" 2>/dev/null || true' EXIT TERM INT
exec python3 app_producer.py
