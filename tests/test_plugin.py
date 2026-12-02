import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PluginTest(unittest.TestCase):
    def test_hook_command_does_not_receive_the_card_body(self):
        for name in ("claude", "codex"):
            config = json.loads((ROOT / "plugins" / name / "hooks" / "hooks.json").read_text())
            commands = []
            for event in config["hooks"].values():
                for group in event:
                    for hook in group["hooks"]:
                        commands.append(hook["command"])
            self.assertEqual(commands, ["melody inbox --hook", "melody inbox --hook"])

    def test_manifests_use_the_client_default_paths(self):
        claude = json.loads((ROOT / "plugins" / "claude" / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual(claude["name"], "melody")
        codex = json.loads((ROOT / "plugins" / "codex" / ".codex-plugin" / "plugin.json").read_text())
        self.assertEqual(codex["hooks"], "./hooks/hooks.json")
        self.assertEqual(codex["skills"], "./skills/")
        claude_market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
        self.assertEqual(claude_market["plugins"][0]["source"], "./plugins/claude")
        codex_market = json.loads((ROOT / ".agents" / "plugins" / "marketplace.json").read_text())
        self.assertEqual(codex_market["plugins"][0]["source"]["path"], "./plugins/codex")

    def test_the_melody_command_is_declared(self):
        import tomllib

        project = tomllib.loads((ROOT / "pyproject.toml").read_text())
        self.assertEqual(project["project"]["scripts"]["melody"], "melody.cli:main")


if __name__ == "__main__":
    unittest.main()
