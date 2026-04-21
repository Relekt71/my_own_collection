#!/usr/bin/python

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module
version_added: "1.0.0"
short_description: Creates a text file on remote host
description:
    - This module creates a text file on the remote host with specified content.
    - If the file already exists with the same content, no changes are made.
options:
    path:
        description:
            - Absolute path where the file should be created
        required: true
        type: str
    content:
        description:
            - Content to write to the file
        required: true
        type: str
author:
    - Mihail Trofimov (@Relekt71)
'''

EXAMPLES = r'''
- name: Create a file with content
  my_own_module:
    path: /tmp/test.txt
    content: "Hello, World!"

- name: Create a multi-line file
  my_own_module:
    path: /tmp/config.txt
    content: |
      line 1
      line 2
      line 3
'''

RETURN = r'''
path:
    description: Path to the created/updated file
    type: str
    returned: always
    sample: '/tmp/test.txt'
content:
    description: Content that was written to the file
    type: str
    returned: always
    sample: 'Hello, World!'
'''

import os
from ansible.module_utils.basic import AnsibleModule

def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        path='',
        content=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']
    result['path'] = path
    result['content'] = content

    # Check if file exists and has the same content
    file_exists = os.path.exists(path)
    content_matches = False
    
    if file_exists:
        try:
            with open(path, 'r') as f:
                existing_content = f.read()
                content_matches = (existing_content == content)
        except (IOError, OSError):
            content_matches = False

    # Check mode
    if module.check_mode:
        result['changed'] = not (file_exists and content_matches)
        module.exit_json(**result)

    # Create or update file if needed
    if not file_exists or not content_matches:
        try:
            # Ensure directory exists
            directory = os.path.dirname(path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
            
            # Write content to file
            with open(path, 'w') as f:
                f.write(content)
            result['changed'] = True
        except (IOError, OSError) as e:
            module.fail_json(msg="Failed to write file: {}".format(str(e)), **result)

    module.exit_json(**result)

def main():
    run_module()

if __name__ == '__main__':
    main()