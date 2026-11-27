# Ansible Collection - qt.demo

Documentation for the collection.

```bash
 ansible-galaxy collection build

 ansible-galaxy collection install qt-demo-1.0.0.tar.gz --force

```


```yaml
- name: demo
  hosts: all
  tasks:
    - name: Run the role
      ansible.builtin.include_role:
        name: qt.demo.hello

    - name: call module
      qt.demo.greet:
        name: student
      register: result

    - name: show result
      ansible.builtin.debug:
        msg: "{{ result.message }}"
```


```yaml
 tasks:
    - name: Remove logs older than 30 days
      qt.demo.log_cleanup:
        paths:
          - /var/log
          - /opt/app/logs
        retention_days: 30
        patterns:
          - "*.log"
          - "*.log.*"
      register: cleanup_result

    - name: Display cleanup result
      ansible.builtin.debug:
        var: cleanup_result

```
