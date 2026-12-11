import execute_shell_command as shell
import unittest
import sys
from unittest import mock

class TestShellCommand(unittest.TestCase):
    def test_shell_command(self):
        result, status = shell.execute_shell_command('echo Khanna')
        self.assertEqual(result.decode('utf8').rstrip("\r\n"), 'Khanna')
        self.assertEqual(status, 0)

    def test_shell_command_exception_returns_tuple(self):
        # Popen itself failing must still give an unpackable (output, status) pair
        with mock.patch.object(shell.subprocess, 'Popen', side_effect=OSError('boom')):
            with mock.patch('builtins.print') as fake_print:
                result, status = shell.execute_shell_command('echo never')
        self.assertEqual(result, b'')
        self.assertEqual(status, 105)
        fake_print.assert_called_once_with('Exception Occurred while executing module : boom')

    def test_shell_command_non_zero_status(self):
        result, status = shell.execute_shell_command('exit 3')
        self.assertEqual(status, 3)
        self.assertIsInstance(result, bytes)

if __name__ == '__main__':
    unittest.main(verbosity=2)

