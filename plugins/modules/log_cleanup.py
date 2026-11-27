
#!/usr/bin/python

from ansible.module_utils.basic import AnsibleModule
import os
import time
import fnmatch


def main():

    module = AnsibleModule(
        argument_spec={
            "paths": {
                "type": "list",
                "elements": "path",
                "required": True
            },
            "retention_days": {
                "type": "int",
                "default": 30
            },
            "patterns": {
                "type": "list",
                "elements": "str",
                "default": ["*.log", "*.log.*"]
            }
        },
        supports_check_mode=True
    )

    paths = module.params["paths"]
    retention_days = module.params["retention_days"]
    patterns = module.params["patterns"]

    if retention_days < 0:
        module.fail_json(msg="retention_days cannot be negative")

    cutoff_time = time.time() - (retention_days * 86400)

    deleted_files = []
    eligible_files = []
    errors = []

    for base_path in paths:

        if not os.path.isdir(base_path):
            errors.append(f"Directory does not exist: {base_path}")
            continue

        for root, dirs, files in os.walk(base_path, followlinks=False):

            # Do not traverse symbolic-link directories
            dirs[:] = [
                d for d in dirs
                if not os.path.islink(os.path.join(root, d))
            ]

            for filename in files:

                file_path = os.path.join(root, filename)

                if os.path.islink(file_path):
                    continue

                if not any(
                    fnmatch.fnmatch(filename, pattern)
                    for pattern in patterns
                ):
                    continue

                try:
                    if not os.path.isfile(file_path):
                        continue

                    if os.path.getmtime(file_path) < cutoff_time:

                        eligible_files.append(file_path)

                        if not module.check_mode:
                            os.remove(file_path)
                            deleted_files.append(file_path)

                except OSError as exc:
                    errors.append(f"{file_path}: {exc}")

    if errors:
        module.fail_json(
            msg="Some log files could not be processed",
            errors=errors,
            eligible_files=eligible_files,
            deleted_files=deleted_files,
            changed=bool(deleted_files)
        )

    module.exit_json(
        changed=bool(eligible_files) if module.check_mode
                else bool(deleted_files),
        retention_days=retention_days,
        eligible_count=len(eligible_files),
        deleted_count=len(deleted_files),
        eligible_files=eligible_files if module.check_mode else [],
        deleted_files=deleted_files,
        msg="Log cleanup completed"
    )


if __name__ == "__main__":
    main()
