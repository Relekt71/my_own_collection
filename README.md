# my_own_namespace.yandex_cloud_elk Collection

This collection provides custom Ansible modules and roles for file management.

## Included content

### Modules
- **file_creator** - Creates text files on remote hosts with specified content

### Roles
- **file_creator_role** - Role that uses file_creator module to create files

## Installation

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz

Usage examples
Using file_creator module directly
yaml

- name: Create a configuration file
  my_own_namespace.yandex_cloud_elk.file_creator:
    path: /etc/app/config.txt
    content: |
      setting1=value1
      setting2=value2

Using file_creator_role
yaml

- hosts: all
  roles:
    - role: my_own_namespace.yandex_cloud_elk.file_creator_role
      vars:
        file_path: /tmp/myfile.txt
        file_content: "Custom content"

Building the collection
bash

ansible-galaxy collection build

License

GNU General Public License v3.0
