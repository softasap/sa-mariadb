sa-mariadb
==========

Installs MariaDB from the official `mariadb.org` repositories
(Debian/Ubuntu via apt from `deb.mariadb.org`, EL 9 via yum from
`yum.mariadb.org`) — LTS (11.4 / 11.8) by default, with optional
hardening, database/user management and console colorizer. Alpine is
supported via the distribution package (mariadb.org publishes no apk
repository there).

Release selection
-----------------

```YAML
  roles:
    - role: "sa-mariadb"                # newest MariaDB 11.8 LTS (default)
```

```YAML
  roles:
    - role: "sa-mariadb"
      mariadb_release: "11.4"           # previous LTS series
      # mariadb_release: "11.8.8"      # or pinned version (package glob)
```

Full parameter list (all optional):

| Variable               | Default     | Description                                            |
|------------------------|-------------|--------------------------------------------------------|
| `mariadb_release`      | `lts`       | `lts`, series (`"11.4"`, `"11.8"`, `"12.3"`, `"13.0"`) or pinned version (`"11.8.8"`); ignored on Alpine |
| `mariadb_lts_series`   | `"11.8"`    | Which LTS `mariadb_release: lts` resolves to            |
| `mariadb_state`        | `latest`    | Package state (`latest` tracks the enabled series)     |
| `mariadb_root_user`    | `root`      | Administrative user                                     |
| `mariadb_root_password`| `Devroot1!` | Root password ("development root"; must not contain `#`/`;` — option files treat them as comments — set right after install via socket) |
| `mariadb_socket`       | derived     | Unix socket path per OS family                         |
| `option_harden_mysql`  | `true`      | Remove anonymous users, remote root, test database     |
| `mariadb_settings`     | `{}`        | Rendered into the distro drop-in `99-sa-mariadb.cnf`    |
| `mysql_databases`      | `[]`        | Databases to create                                     |
| `mysql_users`          | `[]`        | Users to create                                         |

Advanced:

```YAML
  roles:
    - role: "sa-mariadb"
      mariadb_release: "11.4"
      mariadb_root_password: "s3cr3t"
      mariadb_settings:
        max_connections: 200
        bind-address: "0.0.0.0"
      mysql_databases:
        - name: app_db
          encoding: utf8mb4
          collation: utf8mb4_general_ci
      mysql_users:
        - name: app_user
          host: "%"
          password: dYud8LHBBptGN96LSn0e
          priv: "app_db.*:ALL"
```

Testing
-------

- libvirt acceptance matrix (every supported OS × both LTS series, plus
  Rocky 9 and Alpine 3.19): `make molecule-libvirt`
- docker scenario (CI parity): `make molecule-docker`

Usage with ansible galaxy workflow
----------------------------------

If you installed the sa-mariadb role using the command
`ansible-galaxy install softasap.sa_mariadb`, add the role to your playbook:

    - hosts: servers
      roles:
        - role: softasap.sa_mariadb

Dependencies
------------

- `community.mysql` collection (database/user management).
- PyMySQL on the target (installed by the role).
