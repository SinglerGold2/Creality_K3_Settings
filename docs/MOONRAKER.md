# Moonraker on the K3

The K3 does not use a Moonraker configuration in `printer_data/config`. Moonraker is started with the vendor file:

```text
/usr/share/moonraker/moonraker.py -c /usr/share/moonraker/moonraker.conf
```

A `moonraker.conf` copied into `/mnt/UDISK/printer_data/config` is ignored unless the service command is changed.

## Settings in the vendor file

| Section | Setting |
|---|---|
| `[server]` | `host: 0.0.0.0`, `port: 7125`, `klippy_uds_address: /tmp/klippy_uds` |
| `[file_manager]` | `queue_gcode_uploads: False`, `check_klipper_config_path: True` |
| `[data_store]` | `temperature_store_size: 600`, `gcode_store_size: 1000` |
| `[authorization]` | `force_logins: False`; `trusted_clients` include `192.168.0.0/16` |
| `[octoprint_compat]` | enabled |
| `[history]` | enabled |

The full `trusted_clients` list is `10.0.0.0/8`, `127.0.0.0/8`, `169.254.0.0/16`, `172.16.0.0/12`, `192.168.0.0/16`, `198.19.0.0/16`, `FE80::/10` and `::1/128`.

## Security

Moonraker is reachable from the whole LAN without a login. The printer must not be exposed to the internet. This is the vendor default and not changed by this repository.

## Using your own file

To use a file in `printer_data/config`, change the service command to:

```text
-c /mnt/UDISK/printer_data/config/moonraker.conf
```

Copy the vendor file first and keep a backup. This is a service change, not a configuration file change, and it is not part of this repository.
