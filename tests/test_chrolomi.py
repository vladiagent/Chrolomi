"""Regression tests for the inputs, native mappings and generated documentation."""
from copy import deepcopy
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unittest
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from generate import outputs
from palette import ANSI, FLAVORS, ROOT, contrast, schema, unique, validate
from ports import render
from validate import check_port, obj

try:
    from jsonschema import Draft202012Validator
except ImportError:
    Draft202012Validator = None


def palettes():
    return {slug: obj(f"palettes/{slug}.json") for slug in FLAVORS}


class Palettes(unittest.TestCase):
    def setUp(self):
        self.p = palettes()["fern"]

    def test_baselines(self):
        self.assertEqual(self.p["colors"]["accent"], "#91A88E")
        for slug, p in palettes().items():
            with self.subTest(flavor=slug):
                ratios = validate(slug, p)
                self.assertEqual(len(ratios), 60)
                self.assertGreaterEqual(ratios["muted/overlay"], 4.5)

    def test_relative_luminance(self):
        self.assertEqual(contrast("#000000", "#FFFFFF"), 21)
        self.assertEqual(contrast("#616161", "#616161"), 1)
        self.assertAlmostEqual(contrast("#FFFFFF", "#777777"), 4.478, places=3)

    def test_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            json.loads('{"colors":{"red":1,"red":2}}', object_pairs_hook=unique)

    def invalid_samples(self):
        for target, key, value in [
            ("colors", "text", "#ffaa99"), ("colors", "unexpected", "#455667"),
            ("ansi", "red", None), ("ansi", "brightRed", "#ABC"),
            (None, "mode", "light"), (None, "name", "Bogus"), (None, "colors", []),
        ]:
            p = deepcopy(self.p)
            (p[target] if target else p)[key] = value
            yield p
        for group, key in [("colors", "secondary"), ("ansi", "brightCyan")]:
            p = deepcopy(self.p)
            del p[group][key]
            yield p

    def test_invalid_input(self):
        for p in self.invalid_samples():
            with self.assertRaises(ValueError):
                validate("fern", p)

    @unittest.skipUnless(Draft202012Validator, "install jsonschema to run the external schema test")
    def test_json_schema(self):
        definition = obj("scripts/palette.schema.json")
        self.assertEqual(schema(), definition)
        Draft202012Validator.check_schema(definition)
        validator = Draft202012Validator(definition)
        for p in palettes().values():
            validator.validate(p)
        for p in self.invalid_samples():
            self.assertFalse(validator.is_valid(p))

    def test_unreadable_muted_text(self):
        self.p["colors"]["muted"] = self.p["colors"]["background"]
        with self.assertRaisesRegex(ValueError, "muted/background"):
            validate("fern", self.p)

    def test_duplicate_syntax_and_ansi(self):
        for group in ("colors", "ansi"):
            p = deepcopy(self.p)
            p[group]["blue"] = p[group]["red"]
            with self.assertRaisesRegex(ValueError, "duplicate"):
                validate("fern", p)


class Renderers(unittest.TestCase):
    def test_every_flavor_in_every_port(self):
        ports = set(obj("scripts/ports.json"))
        for slug, p in palettes().items():
            with self.subTest(flavor=slug):
                self.assertEqual({path.split("/")[0] for path in render(slug, p)}, ports)
                check_port(slug, p)

    def test_ansi_order(self):
        expected = "black red green yellow blue purple cyan white".split()
        self.assertEqual(ANSI, expected + ["bright" + k.title() for k in expected])

    def test_propagation(self):
        data = palettes()
        before = outputs(data)
        data["fern"]["colors"]["blue"] = "#9ABCEA"
        validate("fern", data["fern"])
        after = outputs(data)
        changed = {path for path in after if before[path] != after[path]}
        self.assertIn("ports/vscode/themes/fern.json", changed)
        self.assertIn("assets/previews/fern.svg", changed)
        self.assertIn("ports/bash/fern.bash", changed)
        self.assertIn("README.md", changed)
        self.assertFalse(any("canopy" in path.lower() for path in changed))

    def test_preview_uses_only_palette(self):
        data = palettes()
        for path, body in outputs(data).items():
            if path.startswith("assets/previews/"):
                p = data[Path(path).stem.split("-")[0]]
                ElementTree.fromstring(body)
                hues = set(re.findall("#[A-F0-9]{6}", body))
                self.assertTrue(hues)
                self.assertLessEqual(hues, set(p["colors"].values()) | set(p["ansi"].values()))

    def test_shell_syntax(self):
        for shell in ("bash", "zsh"):
            with self.subTest(shell=shell):
                if not shutil.which(shell):
                    self.skipTest(f"{shell} is unavailable")
                for slug in FLAVORS:
                    path = ROOT / f"ports/{shell}/{slug}.{shell}"
                    subprocess.run([shell, "-n", path], check=True)

    def test_ansi_sample(self):
        output = subprocess.check_output(["bash", ROOT / "scripts/ansi.sh"], text=True)
        self.assertEqual(re.findall(r"\x1b\[(\d+)m    ", output),
                         [str(i + base) for base in (40, 100) for i in range(8)])


if __name__ == "__main__":
    unittest.main()
