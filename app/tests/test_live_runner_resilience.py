"""SF-05: Resilience tests for optional resumable live validation helper."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from ai300 import core, live_runner


class LiveRunnerResilienceTests(unittest.TestCase):
    def test_dry_run_and_missing_confirm_live_exit_2(self):
        buf = io.StringIO()
        with tempfile.TemporaryDirectory() as temp:
            tmp_root = Path(temp)
            (tmp_root / "course-contract.json").write_text((core.ROOT / "course-contract.json").read_text())
            with patch.object(live_runner, "ROOT", tmp_root):
                with redirect_stdout(buf):
                    rc_no_confirm = live_runner.main(["--demo", "m1-demo1"])
                self.assertEqual(rc_no_confirm, 2)
                self.assertIn("Explicit opt-in required", buf.getvalue())

                buf = io.StringIO()
                with redirect_stdout(buf):
                    rc_dry = live_runner.main(["--demo", "all", "--dry-run"])
                self.assertEqual(rc_dry, 0)
                self.assertIn("DRY_RUN_COMPLETE", buf.getvalue())
                self.assertIn("[dependency-safe retention]", buf.getvalue())

    def test_hold_checkpoint_resume_secret_redaction_and_failure_cleanup(self):
        with tempfile.TemporaryDirectory() as temp:
            tmp_root = Path(temp)
            (tmp_root / "course-contract.json").write_text((core.ROOT / "course-contract.json").read_text())
            cfg = tmp_root / "config.local.json"
            cfg.write_text("{}")
            calls = []

            def fake_stream(cmd, *, cwd, log_file):
                joined = " ".join(cmd)
                calls.append(joined)
                log_file.parent.mkdir(parents=True, exist_ok=True)
                with log_file.open("a", encoding="utf-8") as fh:
                    fh.write(core.redact_secrets("Authorization: Bearer secret_token_xyz AZURE_CLIENT_SECRET=mysecret123\n"))
                # Simulate HOLD for manual review on step 1 first run, then PASS on resume
                if "demo3-evaluate-rag-variants" in joined and "lab-step.sh 1" in joined and calls.count(joined) == 1:
                    return 2, "HOLD: Manual semantic review required in rag-variants-review.jsonl"
                # Simulate step 3 failure on m3-demo4 to test failure-safe cleanup
                if "demo4-monitor-canary-and-verify-rollback" in joined and "lab-step.sh 2" in joined:
                    return 2, "HOLD: transient monitor error"
                return 0, "OK"

            with patch.object(live_runner, "ROOT", tmp_root), patch.object(live_runner, "config_path", return_value=cfg), patch.object(live_runner, "_stream_command", side_effect=fake_stream):
                # Run m1-demo3 -> pauses cleanly at HOLD (exit 3)
                buf = io.StringIO()
                with redirect_stdout(buf):
                    rc1 = live_runner.main(["--demo", "m1-demo3", "--confirm-live"])
                self.assertEqual(rc1, 3)
                ckpt = core.read(live_runner.checkpoint_path("m1-demo3"))
                self.assertEqual(ckpt["status"], "HOLD_MANUAL_REVIEW")
                self.assertTrue(ckpt["demos"]["m1-demo3"]["up"])
                self.assertEqual(ckpt["demos"]["m1-demo3"]["completed_steps"], [])

                # Resume m1-demo3 -> MUST NOT rerun preflight or lab-up!
                calls_before = len(calls)
                buf2 = io.StringIO()
                with redirect_stdout(buf2):
                    rc2 = live_runner.main(["--demo", "m1-demo3", "--resume", "--confirm-live"])
                self.assertEqual(rc2, 0)
                resumed_cmds = calls[calls_before:]
                self.assertFalse(any("lab-up.sh" in c for c in resumed_cmds))
                self.assertTrue(any("lab-step.sh 1" in c for c in resumed_cmds))
                self.assertTrue(any("lab-down.sh" in c for c in resumed_cmds))

                # Verify secret redaction in logs
                logs = list((tmp_root / "runs" / "logs").glob("*.log"))
                self.assertTrue(logs)
                for lf in logs:
                    txt = lf.read_text()
                    self.assertNotIn("secret_token_xyz", txt)
                    self.assertNotIn("mysecret123", txt)

                # Failure-safe cleanup on m3-demo4 step 2 triggers lab-down.sh automatically
                calls.clear()
                with redirect_stdout(io.StringIO()):
                    rc3 = live_runner.main(["--demo", "m3-demo4", "--confirm-live"])
                self.assertEqual(rc3, 2)
                self.assertTrue(any("lab-down.sh" in c for c in calls))


if __name__ == "__main__":
    unittest.main()
