#!/usr/bin/env bash
# Run by David, only when the pdlf_developer password is not known: sets a new one, typed twice.
# The database's main password is loaded from C:\pdlf\.env and never shown.
set -euo pipefail
cd /mnt/c/pdlf
set -a; source .env; set +a
powershell.exe -NoProfile -Command "\$env:PGPASSWORD='$PGADMIN_PASSWORD'; & 'C:\Program Files\PostgreSQL\15\bin\psql.exe' -h 127.0.0.1 -p 5433 -U postgres -d pdlf -w -c '\password pdlf_developer'; exit \$LASTEXITCODE"
