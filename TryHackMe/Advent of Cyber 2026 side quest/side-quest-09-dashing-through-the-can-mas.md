# Side Quest 9 - Dashing Through the CAN-mas

Created By: Shankar Adhikary (hacker_anna)

Guide for [Side Quest 9: Dashing Through the CAN-mas](https://tryhackme.com/room/sq9-dashing-through-the-canmas-gffgrw), from Advent of Cyber 2026. The sequence goes through the PeakBoard, the Fleet Registry, and a diagnostic gateway on the CAN bus. The three steps below were reproduced on the room's Lab Machine. Use a local Kali connected to the TryHackMe VPN; start only the Lab Machine and replace the IP with the one from your instance. Starting the AttackBox is not necessary.

```bash
export TARGET='IP_DA_LAB_MACHINE'
```

## First flag: legacy PeakBoard cookie

The portal at `http://${TARGET}/` uses PHP and SQLite. At login, the `username` field accepts the string `admin'-- -`, which comments out the password check and creates an administrative session. Confirm the redirect to `/dashboard.php` and the `PHPSESSID` cookie before analyzing the second session mechanism.

Before generating the cookie, obtain `APP_SECRET` through the download function at `/documents.php`. It removes the `../` sequence from the `download` parameter only once. When it receives `....//includes/config.php`, the removal leaves `../includes/config.php`, and `readfile` returns the PHP code as text. Use the administrative session created at login: the response must start with `<?php` and contain the definition of `APP_SECRET`. The script below performs this read and extracts the value automatically, without printing or storing it in the guide. A direct attempt with `../includes/config.php` was rejected; the overlapping sequence was confirmed on the new Lab Machine.

The login **does not need to issue** a `pb_prefs` cookie for the flaw to exist. The authentication code also processes this cookie when the client sends it: it decodes Base64, separates an HMAC-SHA256 from the compressed bytes, decompresses them, and calls `unserialize`. The later check only requires the main value to be an array; objects inside it are still constructed. A `BatchProcessor` with a non-empty `pending` calls `process` on its `handler` in the destructor. If the handler is `CacheWarmer`, the method writes `pending` to `storePath/entryKey`.

`APP_SECRET` is the fixed part of the signature. The script [sq9_cookie_shell.py](scripts/sq9_cookie_shell.py) obtains this part through the vulnerable download, tests the 256 possible values of `RUNTIME_KEY`, signs an array that contains the two objects, and verifies whether the temporary PHP file was created. It confirms execution with the marker `SQ9_EXEC_OK`:

```bash
python3 scripts/sq9_cookie_shell.py "$TARGET"
```

The file created is `/pb_exec.php`. It accepts a Base64-encoded PHP snippet in the `c` field. Use [sq9_php_exec.py](scripts/sq9_php_exec.py) to examine this instance's configuration. Direct execution functions are disabled, and `open_basedir` restricts the reading done by PHP; therefore, do not try to read `/entrypoint.sh` with `file_get_contents`:

```bash
printf "echo ini_get('disable_functions'), PHP_EOL, ini_get('open_basedir');\n" > sq9_php_config.php
python3 scripts/sq9_php_exec.py "$TARGET" sq9_php_config.php
```

`mail()` and `putenv()` remain available. The constructor in [sq9_ldexec.c](scripts/sq9_ldexec.c) executes a command when a library is loaded via `LD_PRELOAD`. [sq9_ldexec.py](scripts/sq9_ldexec.py) transfers the library temporarily through the PHP helper, triggers `mail()`, and returns the output. This shell process allows reading the entrypoint outside `open_basedir`, finding the instance's root password, and running the SUID binary `/readflag`:

```bash
gcc -shared -fPIC -o sq9_ldexec.so scripts/sq9_ldexec.c
printf 'id\n' > sq9_cmd.txt
python3 scripts/sq9_ldexec.py "$TARGET" sq9_ldexec.so sq9_cmd.txt
printf 'cat /entrypoint.sh\n' > sq9_cmd.txt
python3 scripts/sq9_ldexec.py "$TARGET" sq9_ldexec.so sq9_cmd.txt
printf '/readflag\n' > sq9_cmd.txt
python3 scripts/sq9_ldexec.py "$TARGET" sq9_ldexec.so sq9_cmd.txt
```

Confirm the user returned by `id` and keep the entrypoint password only for the duration of the lab run. `/readflag` is a SUID binary on the instance that prints the first flag; `/flag.txt` contains the same value. The helper and the temporary files disappear when the Lab Machine restarts, so repeat the cookie creation if you renew the instance.

Answer: `[REDACTED]`

## Second flag: Fleet Registry and JSON in the diagnostics

The Fleet Registry is at `10.10.10.2:8080`, on the internal network of the first machine. Kali cannot reach this address directly. The `pb-fleet-syncd` binary on the first machine makes a health call to the Fleet with the user `svc_waf`; the body of that request and the password defined in `/entrypoint.sh` made it possible to authenticate a session on the service. The Fleet page points to `/api/diagnostics`.

The `service` parameter of the diagnostics is used in a SQLite query. In reproduction, `GET /api/diagnostics?service=' OR 1=1-- -` and the same value in a `POST` form returned `403 WAF_DENY`. Sending the filter as JSON via `POST /api/diagnostics` reached the handler: `"service":"' OR 1=1-- -"` returned the four services. The difference lies in the WAF's inspection of the body, not in a new authorization.

A `UNION SELECT 1,2,3,4,5,6` confirmed that the response has six columns and that the second one appears as `service_name`. Then, `UNION SELECT 0,name,sql,0,0,0 FROM sqlite_master WHERE type='table'-- -` revealed the schema of `waf_bypass_flags (id,flag,note)`. Only then query that table, without inserting the complete answer into the guide:

```text
POST /api/diagnostics HTTP/1.1
Content-Type: application/json
Cookie: <FLEET_SESSION>

{"service":"' UNION SELECT 0,flag,note,0,0,0 FROM waf_bypass_flags-- -"}
```

The script [sq9_fleet_registry.py](scripts/sq9_fleet_registry.py) uses the PHP helper from the first step as a TCP bridge. It asks for the Fleet password in the terminal, logs in as `svc_waf`, and sends only the query needed for the diagnostics. It contains no password or flag:

```bash
python3 scripts/sq9_fleet_registry.py --box1 "http://${TARGET}/pb_exec.php"
```

Confirm that the service response returned the flag in the `service_name` field. If the login fails, reread the password of the **current instance**; renewing the Lab Machine removes the helper and requires redoing the first step.

Answer: `[REDACTED]`

## Third flag: SecurityAccess on the CAN gateway

The first machine can reach the `10.10.10.0/24` network, and the Fleet Registry routes to the automotive network `10.10.20.0/24`. To reach the CAN service, log in as root on the first machine with the password found in the entrypoint and add the temporary route. The command below uses the same `sq9_ldexec.py` from the first step; replace the placeholder with the password of **your** instance and delete the local file after confirming the route:

```bash
cat > sq9_route_cmd.txt <<'EOF'
printf '%s\n' 'ENTRYPOINT_PASSWORD' | su root -c 'ip route replace 10.10.20.0/24 via 10.10.10.2 && ip route show 10.10.20.0/24'
EOF
python3 scripts/sq9_ldexec.py "$TARGET" sq9_ldexec.so sq9_route_cmd.txt
rm sq9_route_cmd.txt
```

The service at `10.10.20.3:29536` carries 12-byte CAN frames: a four-byte arbitration ID in network byte order and eight bytes of data. Larger messages use ISO-TP. The diagnostic ECU receives on ID `0x7e7` and responds on `0x7ef`.

Open the extended UDS session with `10 03`. SecurityAccess uses two levels: request the seeds with `27 01` and `27 03`, and respond with `27 02` and `27 04`. In each response, the key is the four big-endian bytes of `crc32(seed)`. Confirm `67 02` and `67 04` before reading memory with service `0x23` (ReadMemoryByAddress).

[sq9_can_gateway.py](scripts/sq9_can_gateway.py) implements this exchange, the ISO-TP flow control, and a read in small windows. It looks for the flag pattern only in the Lab Machine's response; it does not provide a ready-made value:

```bash
python3 scripts/sq9_can_gateway.py \
  --box1 "http://${TARGET}" \
  --gateway 10.10.20.3 --port 29536 \
  --start 0x0000 --end 0x3000 --step 0x20
```

Check for the messages `UNLOCKED level=1`, `UNLOCKED level=3`, and the line `FOUND`. If you see `CONNECT_ERROR`, check the route and whether the first machine is still running; if you see `UNLOCK_FAILED`, open a new connection before trying again.

Answer: `[REDACTED]`

## Auxiliary files

- [sq9_cookie_shell.py](scripts/sq9_cookie_shell.py) - establishes the session, reads `APP_SECRET` through the vulnerable download, tests the nonce, and installs the temporary PHP helper.
- [sq9_php_exec.py](scripts/sq9_php_exec.py) - sends a local PHP snippet to the helper.
- [sq9_ldexec.c](scripts/sq9_ldexec.c) - executes a command when the library is loaded through the constructor.
- [sq9_ldexec.py](scripts/sq9_ldexec.py) - transfers the library and captures the command output.
- [sq9_fleet_registry.py](scripts/sq9_fleet_registry.py) - authenticates to the Fleet and queries the table for the second proof without embedded credentials.
- [sq9_can_gateway.py](scripts/sq9_can_gateway.py) - negotiates SecurityAccess and reads the gateway's memory.

When finished, delete the local files containing passwords, remove the temporary route if the Lab Machine is still running, and shut down the Lab Machine from the room.

[Back to the 2026 Side Quests](README.md)
