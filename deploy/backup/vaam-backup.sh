#!/bin/bash
# VAAM backup: PostgreSQL dump + media + .env -> /var/backups/vaam
# Runs daily from systemd (vaam-backup.timer). Keeps the last 14 days.
set -euo pipefail
APP_DIR=/home/vaam/app
DEST=/var/backups/vaam
STAMP=$(date +%Y%m%d_%H%M%S)
set -a; . "$APP_DIR/.env"; set +a
umask 077
mkdir -p "$DEST"
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT
PGPASSWORD="$DB_PASSWORD" pg_dump -h "${DB_HOST:-localhost}" -U "$DB_USER" -Fc "$DB_NAME" -f "$WORK/db.dump"
cp "$APP_DIR/.env" "$WORK/env"
tar czf "$DEST/vaam_backup_$STAMP.tar.gz" -C "$WORK" db.dump env -C "$APP_DIR" media
find "$DEST" -name 'vaam_backup_*.tar.gz' -mtime +14 -delete
echo "backup ok: $DEST/vaam_backup_$STAMP.tar.gz"
