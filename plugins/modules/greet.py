#!/usr/bin/python
from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: greet
short_description: Returns a greeting
version_added: "1.0.0"
description:
  - Returns a greeting for the given name.
options:
  name:
    description: Name to greet.
    type: str
    required: true
author:
  - Your Name (@yourhandle)
'''

EXAMPLES = r'''
- myname.sample.greet:
    name: World
'''

RETURN = r'''
message:
  description: The greeting text.
  type: str
  returned: always
'''

from ansible.module_utils.basic import AnsibleModule


def main():
    module = AnsibleModule(
        argument_spec=dict(name=dict(type="str", required=True)),
        supports_check_mode=True,
    )
    module.exit_json(changed=False, message="Hello, %s!" % module.params["name"])


if __name__ == "__main__":
    main()
