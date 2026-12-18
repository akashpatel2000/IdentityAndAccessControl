import os
import sys
import tempfile
import subprocess

PORTAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portal.py")

def run_portal(args, cwd):
    result = subprocess.run([sys.executable, PORTAL] + args, cwd=cwd, capture_output=True, text=True)
    return result.stdout.strip(), result.stderr.strip()

def main():
    with tempfile.TemporaryDirectory() as tmpdir:
        commands = [
            ['AddUser', 'romeo', 'pass'],
            ['AddUser', 'anika', 'pass1'],
            ['AddUser', 'anika', 'pass1'],
            ['AddUser', '', 'pass1'],
            ['Authenticate', 'anika', 'pass1'],
            ['Authenticate', 'yash', 'pass1'],
            ['Authenticate', 'anika', 'pass2'],
            ['SetDomain', 'anika', 'admin'],
            ['SetDomain', 'anika', 'admin'],
            ['SetDomain', 'yash', 'admin'],
            ['SetDomain', '', 'admin'],
            ['SetDomain', 'anika', ''],
            ['DomainInfo', 'admin'],
            ['SetType', 'HBO', 'premium_content'],
            ['SetType', 'HBO', 'premium_content'],
            ['SetType', '-', 'premium_content'],
            ['SetType', 'Netflix', ''],
            ['TypeInfo', 'premium_content'],
            ['TypeInfo', ''],
            ['AddAccess', 'delete', 'admin', 'premium_content'],
            ['AddAccess', '', 'admin', 'premium_content'],
            ['AddAccess', 'delete', '', 'premium_content'],
            ['AddAccess', 'delete', 'admin', ''],
            ['AddAccess', 'view', 'admin', 'premium_content'],
            ['AddAccess', 'view', 'premium_user', 'premium_content'],
            ['AddAccess', 'view', 'premium_user', 'premium_content'],
            ['AddAccess', 'view', 'standard_user', 'standard_content'],
            ['CanAccess', 'delete', 'anika', 'HBO'],
            ['CanAccess', 'view', 'anika', 'HBO'],
            ['CanAccess', 'view', 'yash', 'HBO'],
            ['SetDomain', 'romeo', 'premium_user'],
            ['CanAccess', 'view', 'romeo', 'HBO'],
            ['CanAccess', 'delete', 'romeo', 'HBO']
        ]
        
        expected_outputs = [
            "success",
            "success",
            "Error: user exists",
            "Error: username missing",
            "success",
            "Error: no such user",
            "Error: bad password",
            "success",
            "Error: user is already in the domain",
            "Error: no such user",
            "Error: missing user",
            "Error: missing domain",
            "anika",
            "success",
            "Error: object is already in the type",
            "success",
            "Error: missing type",
            "HBO\n-",
            "Error: missing type",
            "success",
            "Error: missing operation",
            "Error: missing domain",
            "Error: missing type",
            "success",
            "success",
            "success",
            "success",
            "success",
            "success",
            "success",
            "error: access denied",
            "success",
            "error: access denied"
        ]
        
        for i, (cmd, expected) in enumerate(zip(commands, expected_outputs)):
            print(f"$ python portal.py {' '.join(cmd)}")
            stdout, stderr = run_portal(cmd, tmpdir)
            if stderr:
                print(stderr)
            else:
                print(stdout)
            print()

if __name__ == '__main__':
    main()
