import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_mariadb_server_installed(host):
    # Alpine calls the distro package 'mariadb', EL names the mariadb.org
    # package 'MariaDB-server', Debian/Ubuntu use 'mariadb-server'.
    if host.system_info.type == 'alpine':
        pkg_name = 'mariadb'
    elif host.system_info.type in ('rocky', 'rhel', 'almalinux', 'centos'):
        pkg_name = 'MariaDB-server'
    else:
        pkg_name = 'mariadb-server'

    pkg = host.package(pkg_name)

    assert pkg.is_installed
