"""Guard critical AI Electronics Lab repository and operating contracts."""
from pathlib import Path
import csv
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositoryContractTests(unittest.TestCase):
    def test_canonical_operating_documents_exist(self):
        required = [
            "README.md",
            "docs/ARCHITECTURE.md",
            "docs/ENGINEERING_RULES.md",
            "docs/RECURSIVE_IMPROVEMENT.md",
            "docs/RESEARCH_NOTES.md",
            "docs/ONE_BUTTON_OPERATOR_LOOP.md",
            "docs/SESSION_CLOSEOUT.md",
            "memory/README.md",
            "memory/PROJECT_STATE.md",
            "evals/README.md",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)

    def test_recursive_loop_and_evidence_gates_are_documented(self):
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        ).lower()
        for stage in (
            "read", "baseline", "diagnose", "propose",
            "test", "review", "integrate", "record",
        ):
            with self.subTest(stage=stage):
                self.assertIn(stage, protocol)
        self.assertIn("must not be self-approved", protocol)
        self.assertIn("model weights", protocol)
        self.assertIn("mandatory session closeout gate", protocol)
        self.assertIn("re-fetch the changed github files", protocol)
        self.assertIn("conversational feedback", protocol)
        self.assertIn("productive-time and wait-time discipline", protocol)

    def test_session_closeout_is_a_completion_gate(self):
        closeout = (ROOT / "docs/SESSION_CLOSEOUT.md").read_text(
            encoding="utf-8"
        ).lower()
        for required in (
            "not complete until",
            "durable outcomes",
            "commit",
            "re-fetch",
            "exact commit",
            "incomplete / not persisted",
            "ci",
        ):
            with self.subTest(text=required):
                self.assertIn(required, closeout)

    def test_one_button_contract_has_single_active_next_task(self):
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        ).lower()
        for required in (
            "run next task", "active next task", "acceptance criteria",
            "refresh github", "not a background daemon",
            "do not access my local device",
            "mandatory persistence closeout",
        ):
            with self.subTest(text=required):
                self.assertIn(required, operator)
        self.assertEqual(operator.count("### ael-002:"), 1)
        self.assertEqual(operator.count("### ael-001:"), 0)

    def test_public_repo_secret_boundary_is_documented(self):
        rules = (ROOT / "docs/ENGINEERING_RULES.md").read_text(
            encoding="utf-8"
        ).lower()
        self.assertIn("secrets", rules)
        self.assertIn("public", rules)
        self.assertIn("persistence is part of completion", rules)
        self.assertIn("no conversational-only improvements", rules)

    def test_active_project_tables_have_headers_and_data(self):
        csv_paths = [
            "projects/001-stm32g0b1-sensor-io/hardware/BOM_DRAFT.csv",
            "projects/001-stm32g0b1-sensor-io/hardware/INTERFACE_PLAN.csv",
        ]
        for relative in csv_paths:
            with self.subTest(path=relative):
                with (ROOT / relative).open(
                    newline="", encoding="utf-8"
                ) as stream:
                    rows = list(csv.reader(stream))
                self.assertGreaterEqual(len(rows), 2)
                self.assertGreaterEqual(len(rows[0]), 4)
                self.assertTrue(all(cell.strip() for cell in rows[0]))

    def test_preliminary_hardware_status_is_not_misrepresented(self):
        project = (ROOT / "projects/001-stm32g0b1-sensor-io/README.md").read_text(
            encoding="utf-8"
        ).lower()
        self.assertIn("preliminary", project)
        self.assertIn("no native kicad schematic/pcb", project)


    def test_cross_chat_continuation_has_run_and_copy_contract(self):
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        ).lower()
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        ).lower()
        readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        closeout = (ROOT / "docs/SESSION_CLOSEOUT.md").read_text(
            encoding="utf-8"
        ).lower()
        for required in (
            "run next task", "copy for new chat",
            "same complete continuation instruction",
            "newly opened chat", "no physical assembly",
            "no stack / no power",
        ):
            with self.subTest(document="operator", text=required):
                self.assertIn(required, operator)
        self.assertIn("copy for new chat", protocol)
        self.assertIn("copy for new chat", readme)
        self.assertIn("copy for new chat", closeout)

    def test_conversational_feedback_and_wait_discipline_are_mandatory(self):
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        ).lower()
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        ).lower()
        rules = (ROOT / "docs/ENGINEERING_RULES.md").read_text(
            encoding="utf-8"
        ).lower()
        closeout = (ROOT / "docs/SESSION_CLOSEOUT.md").read_text(
            encoding="utf-8"
        ).lower()
        checks = (
            (protocol, "every user turn"),
            (protocol, "active analysis/development"),
            (protocol, "avoidable idle wait"),
            (operator, "questions, complaints, corrections"),
            (operator, "do not impose an arbitrary short cap"),
            (rules, "separate work from waiting"),
            (closeout, "explicitly say write this to github"),
        )
        for document, required in checks:
            with self.subTest(text=required):
                self.assertIn(required, document)


    def test_response_delivery_contract_documents_both_controls_and_limit(self):
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        ).lower()
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        ).lower()
        closeout = (ROOT / "docs/SESSION_CLOSEOUT.md").read_text(
            encoding="utf-8"
        ).lower()
        for document, required in (
            (operator, "mandatory response-rendering checklist"),
            (operator, "copy for new chat"),
            (operator, "one source string, two actions"),
            (protocol, "response-delivery regression"),
            (protocol, "cannot prove that a hosted chatgpt response"),
            (closeout, "repeated missing copy control"),
        ):
            with self.subTest(text=required):
                self.assertIn(required, document)


    def test_branch_persistence_is_distinguished_from_main_integration(self):
        protocol = (ROOT / "docs/RECURSIVE_IMPROVEMENT.md").read_text(
            encoding="utf-8"
        ).lower()
        operator = (ROOT / "docs/ONE_BUTTON_OPERATOR_LOOP.md").read_text(
            encoding="utf-8"
        ).lower()
        rules = (ROOT / "docs/ENGINEERING_RULES.md").read_text(
            encoding="utf-8"
        ).lower()
        branch_map = (ROOT / "docs/BRANCH_STATE_AND_PERSISTENCE.md").read_text(
            encoding="utf-8"
        ).lower()
        for document, required in (
            (protocol, "branch topology and integration audit"),
            (protocol, "pr-branch persisted / main not integrated"),
            (operator, "live main"),
            (operator, "ahead/behind"),
            (rules, "distinguish persistence from integration"),
            (branch_map, "not integrated"),
            (branch_map, "ahead"),
            (branch_map, "behind"),
        ):
            with self.subTest(text=required):
                self.assertIn(required, document)


    def test_ci_reporting_distinguishes_actions_runs_from_commit_status(self):
        branch_map = (ROOT / "docs/BRANCH_STATE_AND_PERSISTENCE.md").read_text(
            encoding="utf-8"
        ).lower()
        for required in (
            "status api discrepancy",
            "actions workflow-run endpoint",
            "zero status contexts",
            "exact-head actions workflow runs",
        ):
            with self.subTest(text=required):
                self.assertIn(required, branch_map)


if __name__ == "__main__":
    unittest.main()
