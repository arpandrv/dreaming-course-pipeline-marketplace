"""No package installs/network calls: check selective tooling and fail-closed inputs."""
import contextlib
import importlib.util
import io
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

script = Path(__file__).resolve().parents[1] / "plugins/dreaming-course-pipeline/scripts/check_dependencies.py"
spec = importlib.util.spec_from_file_location("dependencies", script)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)


class OptionalDependencies(unittest.TestCase):
    def test_selection_does_not_pull_the_full_stack(self):
        self.assertEqual([d.package for d in module.applicable_dependencies(["python-pptx"])],
                         ["python-pptx"])
        self.assertEqual(module.applicable_dependencies([]), [])
        with patch.object(module.platform, "system", return_value="Linux"):
            self.assertNotIn("pywin32", [d.package for d in module.applicable_dependencies()])
            with self.assertRaises(ValueError):
                module.applicable_dependencies(["pywin32"])
        with self.assertRaises(ValueError):
            module.applicable_dependencies(["not-a-package"])

    def test_install_requires_an_explicit_selection(self):
        with patch.object(sys, "argv", ["check", "--install-missing"]), \
                patch.object(module, "install") as install, \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            module.main()
        self.assertEqual(error.exception.code, 2)
        install.assert_not_called()

    def test_install_is_limited_to_selected_missing_packages(self):
        absent = [{"package": "Pillow", "installed": False}]
        present = [{"package": "Pillow", "installed": True}]
        with patch.object(sys, "argv", ["check", "--packages", "Pillow", "--install-missing", "--json"]), \
                patch.object(module, "inspect", side_effect=[absent, present]) as inspect, \
                patch.object(module, "install") as install, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(module.main(), 0)
        install.assert_called_once_with(["Pillow"])
        self.assertEqual(inspect.call_args_list[0].args, (["Pillow"],))


if __name__ == "__main__":
    unittest.main()
