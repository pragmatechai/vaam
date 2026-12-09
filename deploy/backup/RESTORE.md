# VAAM restore
```bash
tar xzf vaam_backup_YYYYMMDD_HHMMSS.tar.gz -C /tmp/restore   # db.dump, env, media/
sudo -u postgres pg_restore --clean --if-exists -d vaam_db /tmp/restore/db.dump
cp -r /tmp/restore/media/. /home/vaam/app/media/ && chown -R vaam:www-data /home/vaam/app/media
systemctl restart vaam
```
Backup files contain secrets (.env) and personal data: never commit them. `*.tar.gz`/`*.dump` are in .gitignore.
