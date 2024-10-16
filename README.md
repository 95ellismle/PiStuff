# PiStuff


systemctl status blinds_schedule.service

tail -f /var/log/blinds_schedule.err /var/log/blinds_schedule.out  (should probably just use journalctl at some point)

Service file is at: /etc/systemd/system/blinds_schedule.service (also copied in ./etc)

To restart the service after changes: systemctl restart blinds_schedule.service
