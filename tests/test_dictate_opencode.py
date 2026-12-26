import importlib.util
import unittest
from importlib.machinery import SourceFileLoader
from pathlib import Path

loader = SourceFileLoader("dictate_opencode",
                          str(Path(__file__).parent.parent / "dictate-opencode"))
spec = importlib.util.spec_from_loader(loader.name, loader)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def args(**kw):
    base = dict(run_mode=False, continue_=False, session=None, model=None,
                agent=None, fork=False, auto=False, dir="/tmp/work")
    base.update(kw)
    return mod.argparse.Namespace(**base)


class TestArgv(unittest.TestCase):
    def test_prefill_tui(self):
        argv = mod.build_opencode_argv(args(), "fix the bug")
        self.assertEqual(argv[-3:], ["--prompt", "fix the bug", "/tmp/work"])
        self.assertNotIn("run", argv[1:])

    def test_run_mode(self):
        argv = mod.build_opencode_argv(
            args(run_mode=True, model="prov/model#x", session="s1"), "fix it")
        self.assertEqual(argv[1], "run")
        self.assertEqual(argv[-1], "fix it")
        self.assertIn("--model", argv)

    def test_continue_prefill(self):
        argv = mod.build_opencode_argv(args(continue_=True), "hi")
        self.assertIn("--continue", argv)


class TestHistoryParsing(unittest.TestCase):
    def test_item_text_prefers_result(self):
        item = {"timestamp": "42", "metadata": {
            "result": "clean text", "llmResult": "rawish", "rawResult": "raw"}}
        self.assertEqual(mod.item_text(item), "clean text")
        self.assertEqual(mod.item_ts(item), 42)

    def test_item_text_fallbacks(self):
        self.assertEqual(mod.item_text({"metadata": {"llmResult": " L "}}), "L")
        self.assertEqual(mod.item_text({"metadata": {}}), "")

    def test_latest_ts(self):
        items = [{"timestamp": "3"}, {"timestamp": "9"}, {"timestamp": "5"}]
        self.assertEqual(mod.latest_ts(items), 9)
        self.assertEqual(mod.latest_ts([]), 0)


if __name__ == "__main__":
    unittest.main()
