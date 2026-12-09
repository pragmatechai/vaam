#!/bin/bash
# Run on your own computer: copies server backups to a local folder (off-server copy).
# Usage: bash deploy/backup/pull-backups.sh [local_dir]
DEST="${1:-/d/Pragmatech/Backups/vaam}"
mkdir -p "$DEST"
rsync -av -e "ssh -i $HOME/.ssh/voyage_deploy" root@142.93.115.155:/var/backups/vaam/ "$DEST/" 2>/dev/null \
  || scp -i "$HOME/.ssh/voyage_deploy" "root@142.93.115.155:/var/backups/vaam/vaam_backup_*.tar.gz" "$DEST/"
