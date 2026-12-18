import os
import sys
import tempfile
import subprocess
import unittest

PORTAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portal.py")

class TestPortal(unittest.TestCase):
    def run_portal(self, args, cwd):
        result = subprocess.run([sys.executable, PORTAL] + args, cwd=cwd, capture_output=True, text=True)
        return result.stdout.strip().lower(), result.stderr.strip()

    def test_users(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            stdout, _ = self.run_portal(['AddUser', 'romeo', 'pass'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['AddUser', 'anika', 'pass1'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['AddUser', 'anika', 'pass1'], tmpdir)
            self.assertEqual(stdout, "error: user exists")
            
            stdout, _ = self.run_portal(['AddUser', '', 'pass1'], tmpdir)
            self.assertEqual(stdout, "error: username missing")

    def test_authenticate(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            self.run_portal(['AddUser', 'anika', 'pass1'], tmpdir)
            
            stdout, _ = self.run_portal(['Authenticate', 'anika', 'pass1'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['Authenticate', 'yash', 'pass1'], tmpdir)
            self.assertEqual(stdout, "error: no such user")
            
            stdout, _ = self.run_portal(['Authenticate', 'anika', 'pass2'], tmpdir)
            self.assertEqual(stdout, "error: bad password")

    def test_domains(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            self.run_portal(['AddUser', 'anika', 'pass1'], tmpdir)
            
            stdout, _ = self.run_portal(['SetDomain', 'anika', 'admin'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['SetDomain', 'anika', 'admin'], tmpdir)
            self.assertEqual(stdout, "error: user is already in the domain")
            
            stdout, _ = self.run_portal(['SetDomain', 'yash', 'admin'], tmpdir)
            self.assertEqual(stdout, "error: no such user")
            
            stdout, _ = self.run_portal(['SetDomain', '', 'admin'], tmpdir)
            self.assertEqual(stdout, "error: missing user")
            
            stdout, _ = self.run_portal(['SetDomain', 'anika', ''], tmpdir)
            self.assertEqual(stdout, "error: missing domain")
            
            stdout, _ = self.run_portal(['DomainInfo', 'admin'], tmpdir)
            self.assertEqual(stdout, "anika")

    def test_types(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            stdout, _ = self.run_portal(['SetType', 'HBO', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['SetType', 'HBO', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "error: object is already in the type")
            
            stdout, _ = self.run_portal(['SetType', '-', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['SetType', 'Netflix', ''], tmpdir)
            self.assertEqual(stdout, "error: missing type")
            
            stdout, _ = self.run_portal(['TypeInfo', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "hbo\n-")
            
            stdout, _ = self.run_portal(['TypeInfo', ''], tmpdir)
            self.assertEqual(stdout, "error: missing type")

    def test_access(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            self.run_portal(['AddUser', 'romeo', 'pass'], tmpdir)
            self.run_portal(['AddUser', 'anika', 'pass1'], tmpdir)
            self.run_portal(['SetDomain', 'anika', 'admin'], tmpdir)
            self.run_portal(['SetType', 'HBO', 'premium_content'], tmpdir)
            
            stdout, _ = self.run_portal(['AddAccess', 'delete', 'admin', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['AddAccess', '', 'admin', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "error: missing operation")
            
            stdout, _ = self.run_portal(['AddAccess', 'delete', '', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "error: missing domain")
            
            stdout, _ = self.run_portal(['AddAccess', 'delete', 'admin', ''], tmpdir)
            self.assertEqual(stdout, "error: missing type")
            
            stdout, _ = self.run_portal(['AddAccess', 'view', 'admin', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['AddAccess', 'view', 'premium_user', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['AddAccess', 'view', 'premium_user', 'premium_content'], tmpdir)
            self.assertEqual(stdout, "operation in already added")
            
            stdout, _ = self.run_portal(['AddAccess', 'view', 'standard_user', 'standard_content'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['CanAccess', 'delete', 'anika', 'HBO'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['CanAccess', 'view', 'anika', 'HBO'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['CanAccess', 'view', 'yash', 'HBO'], tmpdir)
            self.assertEqual(stdout, "error: access denied")
            
            stdout, _ = self.run_portal(['SetDomain', 'romeo', 'premium_user'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['CanAccess', 'view', 'romeo', 'HBO'], tmpdir)
            self.assertEqual(stdout, "success")
            
            stdout, _ = self.run_portal(['CanAccess', 'delete', 'romeo', 'HBO'], tmpdir)
            self.assertEqual(stdout, "error: access denied")

if __name__ == '__main__':
    unittest.main()
