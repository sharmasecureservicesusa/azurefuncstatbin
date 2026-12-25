# azurefuncstatbin

Reconstructed and modernized source repository for `sharmasecureservicesusa/azurefuncstatbin`.

Based on `mcr.microsoft.com/azure-functions/python:4-python3.12` with FFmpeg/FFprobe, hardened OpenSSH (`2222/tcp`, opt-in via `SSH_AUTHORIZED_KEYS` or `SSH_ROOT_PASSWORD` with no hardcoded password), and the Flask producer/consumer application in `flaskapp/`.

## Key Fixes over v1.2.1
- Removed hardcoded `root:Docker!` password and legacy weak SSH ciphers (`3des-cbc`, `aes128-cbc`, `hmac-sha1`).
- Replaced Flask 2 `@app.before_first_request` and fixed config load ordering (`app.config.from_object("config")` before `app.secret_key`).
- Fixed `entrypoint.sh` so `app_consumer.py` and `app_producer.py` run cleanly together (or launch Azure Functions host via `AZURE_FUNCTIONS_HOST=true`).
- Installed current Debian `ffmpeg`/`ffprobe` packages instead of unverified static binaries.
