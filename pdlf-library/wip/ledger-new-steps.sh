#!/usr/bin/env bash
# Run once by David: applies ledger-new-steps.sql as the database's superuser.
# The saved password is loaded from C:\pdlf\.env and never shown.
set -euo pipefail
cd /mnt/c/pdlf
set -a; source .env; set +a
powershell.exe -NoProfile -Command "\$env:PGPASSWORD='$PGADMIN_PASSWORD'; & 'C:\Program Files\PostgreSQL\15\bin\psql.exe' -h 127.0.0.1 -p 5433 -U postgres -d pdlf -w -v ON_ERROR_STOP=1 -f 'C:\pdlf\pdlf-library\wip\ledger-new-steps.sql'; exit \$LASTEXITCODE" </dev/null
