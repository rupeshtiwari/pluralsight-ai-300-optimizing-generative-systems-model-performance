"""Offline behavior regressions, not Azure execution or statistical evidence."""
import copy
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
from ai300 import core, demos


class RetrievalDecisionContractTests(unittest.TestCase):
    def test_aggregate_gain_cannot_hide_ndcg_slice_regression(self):
        baseline={'ndcg_at_k':.6,'p95_latency_ms':100,'by_query_type':{'exact_identifier':{'recall_at_k':1.,'ndcg_at_k':.8},'paraphrase':{'recall_at_k':1.,'ndcg_at_k':.4}}}
        candidate={'ndcg_at_k':.7,'p95_latency_ms':100,'by_query_type':{'exact_identifier':{'recall_at_k':1.,'ndcg_at_k':.6},'paraphrase':{'recall_at_k':1.,'ndcg_at_k':.8}}}
        reports={1:{'variants':{'hybrid':baseline},'rows':[{'variant':'hybrid','settings':{'mode':'hybrid','depth':10,'policy_filter':'all'}}]},2:{'variants':{'candidate':candidate},'rows':[{'variant':'candidate','settings':{'mode':'semantic'}}]}}
        run=SimpleNamespace(spec={'latency_budget_ms':1000},previous=reports.__getitem__)
        with patch.object(demos,'Azure'):
            report=demos.hybrid_search(run,3)
        self.assertEqual(report['decision'],'RETAIN_BASELINE')
        self.assertIsNone(report['selected_variant'])
        self.assertEqual(len(report['query_type_regressions']),1)
        regression=report['query_type_regressions'][0]
        self.assertEqual(regression['query_type'],'exact_identifier')
        self.assertEqual(regression['recall_delta'],0)
        self.assertLess(regression['ndcg_delta'],0)
        self.assertEqual(regression['regressed_metrics'],['ndcg_at_k'])

    def test_missing_query_type_evidence_cannot_pass(self):
        baseline={'ndcg_at_k':.6,'by_query_type':{'exact_identifier':{'recall_at_k':1.,'ndcg_at_k':.8}}}
        run=SimpleNamespace(spec={'latency_budget_ms':1000},previous=lambda n:{'variants':{'hybrid':baseline}} if n==1 else {'variants':{'candidate':{'by_query_type':{}}},'rows':[]})
        with patch.object(demos,'Azure'),self.assertRaisesRegex(core.Hold,'Missing query-type evidence'):
            demos.hybrid_search(run,3)

    def make_run(self, path):
        return SimpleNamespace(path=Path(path),attempt=Path(path)/'attempt',state={'run_id':'OFFLINE-TEST'},spec={'sessions':24,'primary_metric':'manual_answer_support','stop_rule':'fixed_sessions_no_early_efficacy'},config={'foundry_deployment':'offline-fixture','foundry_version':'fixture-version'},save=Mock())

    def test_predeclaration_precedes_first_retrieval_and_binds_settings(self):
        with tempfile.TemporaryDirectory() as temp:
            run=self.make_run(temp)
            azure=Mock()
            def inspect_before_dispatch():
                saved=core.read(run.path/'ab-experiment-contract.json')
                self.assertEqual(saved['primary_metric'],'manual_answer_support')
                self.assertEqual(saved['session_count'],24)
                self.assertEqual(saved['fixed_generation']['deployment'],'offline-fixture')
                self.assertEqual(run.state['ab_experiment_contract']['sha256'],core.digest(run.path/'ab-experiment-contract.json'))
                self.assertFalse((run.path/'ab-observations.json').exists())
                raise core.Hold('OFFLINE stop before service dispatch')
            azure.prepare_index.side_effect=inspect_before_dispatch
            with patch.object(demos,'Azure',return_value=azure),self.assertRaisesRegex(core.Hold,'OFFLINE stop'):
                demos.rag_ab(run,1)
            azure.query.assert_not_called()
            first=demos.ab_experiment_contract(run)
            second=demos.ab_experiment_contract(run)
            self.assertEqual(first,second)

    def test_contract_cannot_change_after_predeclaration(self):
        for field in ('sessions','primary_metric','stop_rule','generation','file'):
            with self.subTest(field=field),tempfile.TemporaryDirectory() as temp:
                run=self.make_run(temp); demos.ab_experiment_contract(run)
                original=core.digest(run.path/'ab-experiment-contract.json')
                if field=='sessions': run.spec['sessions']=25
                elif field=='primary_metric': run.spec['primary_metric']='ndcg_at_k'
                elif field=='stop_rule': run.spec['stop_rule']='stop_when_winning'
                elif field=='generation': run.config['foundry_version']='different-version'
                else:
                    saved=core.read(run.path/'ab-experiment-contract.json'); saved['session_count']=25; core.write(run.path/'ab-experiment-contract.json',saved)
                with patch.object(demos,'Azure') as azure,self.assertRaises(core.Hold):
                    demos.rag_ab(run,3)
                azure.assert_not_called()
                if field!='file':self.assertEqual(original,core.digest(run.path/'ab-experiment-contract.json'))

    def test_existing_assignments_cannot_be_retroactively_predeclared(self):
        with tempfile.TemporaryDirectory() as temp:
            run=self.make_run(temp); core.write(run.path/'ab-observations.json',{'sessions':[]})
            with self.assertRaisesRegex(core.Hold,'assignments exist without'):
                demos.ab_experiment_contract(run)
            self.assertFalse((run.path/'ab-experiment-contract.json').exists())

    def test_ab_uncertainty_counts_actual_retained_questions(self):
        # Exercise the real report path with completed offline observations.
        # The subset case prevents substituting the full validation-set size.
        questions=demos.validation()
        self.assertEqual(len(questions),10)
        for session_count,question_count in ((24,10),(6,3)):
            with self.subTest(sessions=session_count),tempfile.TemporaryDirectory() as temp:
                run=self.make_run(temp);run.spec['sessions']=session_count;run.attempt.mkdir()
                experiment=demos.ab_experiment_contract(run)
                sessions=[]
                for i in range(session_count):
                    q=questions[i%question_count]
                    outcome={'status':'COMPLETED','query_id':q['query_id'],'arm':'A' if i%2==0 else 'B'}
                    sessions.append({'status':'COMPLETED','query_id':q['query_id'],'outcome':outcome})
                observed=run.path/'ab-observations.json'
                core.write(observed,{'experiment_contract_sha256':experiment['sha256'],'sessions':sessions})
                run.state['ab_observations']={'path':str(observed),'sha256':core.digest(observed)}
                for name in ('ab-exposures.jsonl','ab-outcomes.jsonl','rag-ab-review.jsonl'):
                    (run.path/name).write_text('')
                reviewed={'rows':[row['outcome'] for row in sessions],
                          'by_variant':{'A':{'manual_answer_support':.5},'B':{'manual_answer_support':.5}}}
                azure=Mock();azure.track.return_value={}
                receipt_file=Path(temp)/'retrieval-decision-receipt.json'
                with patch.object(core,'retrieval_receipt_path',return_value=receipt_file),patch.object(demos,'Azure',return_value=azure),patch.object(demos,'manual_review',return_value=reviewed),patch.object(demos,'summarize',return_value={}):
                    report=demos.rag_ab(run,3)
                self.assertTrue(receipt_file.exists())
                self.assertTrue(report['synthetic_sessions_are_not_real_user_uplift'])
                self.assertEqual(report['retrieval_decision_receipt']['decision'],'COLLECT_MORE_EVIDENCE')
                self.assertIn(f'cover {question_count} distinct questions',report['uncertainty'])
                self.assertIn('No inferential confidence interval is justified',report['uncertainty'])
                self.assertEqual(report['decision'],'COLLECT_MORE_EVIDENCE')
                self.assertEqual(report['assigned_sessions'],session_count)
                self.assertEqual(report['completed_outcomes'],session_count)
                azure.query.assert_not_called()
                azure.generate.assert_not_called()

    def test_invalid_experiment_config_fails_before_live_preflight(self):
        valid={'sessions':24,'primary_metric':'manual_answer_support','stop_rule':'fixed_sessions_no_early_efficacy'}
        core.validate_demo_spec('m1-demo3',valid)
        for patch_value in ({'sessions':0},{'sessions':True},{'primary_metric':'answer_support_proxy'},{'stop_rule':'optional_stopping'}):
            with self.subTest(patch_value=patch_value),self.assertRaises(core.Hold):
                core.validate_demo_spec('m1-demo3',{**valid,**patch_value})

    def test_retrieval_decision_receipt_is_hash_bound_and_verified_downstream(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            receipt_file = root / ".state" / "retrieval-decision-receipt.json"
            with patch.object(core, "retrieval_receipt_path", return_value=receipt_file):
                run_ab = self.make_run(temp)
                run_ab.config = {
                    "foundry_deployment": "offline-fixture",
                    "foundry_version": "fixture-version",
                    "adopted_retrieval": {"mode": "vector", "size": 128, "depth": 10, "field": "mini_vector"},
                }
                rec = core.record_retrieval_decision_receipt(
                    run_ab,
                    "COLLECT_MORE_EVIDENCE",
                    run_ab.config["adopted_retrieval"],
                    {"difference_B_minus_A": 0.0},
                    source_demo="m1-demo3",
                    synthetic_sessions_are_not_real_user_uplift=True,
                )
                self.assertTrue(receipt_file.exists())
                self.assertEqual(len(rec["evidence_sha256"]), 64)
                self.assertTrue(rec["synthetic_sessions_are_not_real_user_uplift"])

                # Matching adopted_retrieval passes downstream in m3-demo1
                azure = Mock()
                azure.query.return_value = ([{"source_id": "s1", "content": "ok"}], [], 1)
                eval_run = SimpleNamespace(
                    config={"adopted_retrieval": {"mode": "vector", "size": 128, "depth": 10, "field": "mini_vector"}},
                    spec={},
                    dependency=lambda *a: {"shortlisted_checkpoints": [{"output_uri": "a"}, {"output_uri": "b"}]},
                )
                azure.c = eval_run.config
                with patch.object(demos, "Azure", return_value=azure),                      patch.object(demos, "validation", return_value=[{"query_id": "q", "question": "Q", "relevance": {"s1": 3}}]),                      patch.object(demos, "submit", return_value={}) as submit_mock:
                    demos.model_evaluate(eval_run, 1)
                submitted_cfg = submit_mock.call_args.args[2]
                self.assertEqual(submitted_cfg["retrieval_provenance"], "VERIFIED_RETRIEVAL_RECEIPT")
                self.assertEqual(submitted_cfg["retrieval_decision_receipt"]["evidence_sha256"], rec["evidence_sha256"])

                # Drift between config.local.json adopted_retrieval and receipt fails closed
                drifted_run = SimpleNamespace(
                    config={"adopted_retrieval": {"mode": "semantic", "size": 192, "depth": 50, "field": "mini_vector"}},
                    spec={},
                    dependency=lambda *a: {"shortlisted_checkpoints": [{"output_uri": "a"}, {"output_uri": "b"}]},
                )
                azure.c = drifted_run.config
                with patch.object(demos, "Azure", return_value=azure), self.assertRaisesRegex(core.Hold, "does not match retained retrieval decision receipt"):
                    demos.model_evaluate(drifted_run, 1)

                # Tampered evidence_sha256 fails closed
                tampered = core.read(receipt_file)
                tampered["evidence_sha256"] = "0" * 64
                core.write(receipt_file, tampered)
                azure.c = eval_run.config
                with patch.object(demos, "Azure", return_value=azure), self.assertRaisesRegex(core.Hold, "receipt hash mismatch"):
                    demos.model_evaluate(eval_run, 1)

    def test_sf01_m3_rejects_unbound_declared_only_missing_or_stale_upstream_proof(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            receipt_file = root / ".state" / "retrieval-decision-receipt.json"
            rep_file = root / "m1d3-step3-report.json"
            rep_file.write_text('{"measured": true}')
            with patch.object(core, "retrieval_receipt_path", return_value=receipt_file):
                # 1. Missing receipt: M3-D1 MUST reject declared-only adopted_retrieval
                eval_run = SimpleNamespace(
                    state={"run_id": "M3D1-RUN"},
                    config={"adopted_retrieval": {"mode": "vector", "size": 128, "depth": 10, "field": "bge_vector", "cutoff": 0.45, "weight": 2.0, "k": 4, "policy_filter": "current"}},
                    spec={},
                    dependency=lambda *a: {"shortlisted_checkpoints": [{"output_uri": "a"}, {"output_uri": "b"}]},
                )
                azure = Mock()
                azure.c = eval_run.config
                azure.query.return_value = ([{"source_id": "s1", "content": "ok"}], [], 1)
                with patch.object(demos, "Azure", return_value=azure), self.assertRaisesRegex(core.Hold, "Missing measured upstream retrieval decision receipt"):
                    demos.model_evaluate(eval_run, 1)

                # 2. Record valid measured receipt with non-default cutoff/weight/k/policy_filter
                m1_run = SimpleNamespace(state={"run_id": "M1D3-REAL"})
                core.record_retrieval_decision_receipt(
                    m1_run,
                    "COLLECT_MORE_EVIDENCE",
                    eval_run.config["adopted_retrieval"],
                    {"difference_B_minus_A": 0.0},
                    source_demo="m1-demo3",
                    source_report_path=str(rep_file),
                )

                # 3. Non-default control drift (cutoff, weight, k, policy_filter) MUST reject in M3-D1
                for key, bad_val in [("cutoff", 0.6), ("weight", 1.0), ("k", 5), ("policy_filter", "all")]:
                    drifted = copy.deepcopy(eval_run.config)
                    drifted["adopted_retrieval"][key] = bad_val
                    drifted_run = SimpleNamespace(state={"run_id": "M3D1"}, config=drifted, spec={}, dependency=eval_run.dependency)
                    azure.c = drifted
                    with self.subTest(drift_key=key), patch.object(demos, "Azure", return_value=azure), self.assertRaisesRegex(core.Hold, "does not match retained retrieval decision receipt"):
                        demos.model_evaluate(drifted_run, 1)

                # 4. Stale/tampered upstream report fails closed
                rep_file.write_text('{"measured": "tampered"}')
                azure.c = eval_run.config
                with patch.object(demos, "Azure", return_value=azure), self.assertRaisesRegex(core.Hold, "source_report_sha256 changed"):
                    demos.model_evaluate(eval_run, 1)

                # 5. Missing upstream report file fails closed
                rep_file.unlink()
                with patch.object(demos, "Azure", return_value=azure), self.assertRaisesRegex(core.Hold, "missing or stale upstream source_report_path"):
                    demos.model_evaluate(eval_run, 1)

    def test_sf01_m1_to_m2_to_m3_continuity_tuned_adopt_and_reject_guards(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            receipt_file = root / ".state" / "retrieval-decision-receipt.json"
            m1_dir = root / "m1d3"
            m1_dir.mkdir()
            with patch.object(core, "retrieval_receipt_path", return_value=receipt_file):
                # M1-D3 ignores unrelated declared adopted_retrieval and binds measured arm A
                questions = demos.validation()
                run_m1 = SimpleNamespace(
                    path=m1_dir,
                    attempt=m1_dir / "step3",
                    state={"run_id": "M1D3-RUN"},
                    spec={"sessions": 4, "primary_metric": "manual_answer_support", "stop_rule": "fixed_sessions_no_early_efficacy", "policy_filter": "current"},
                    config={"foundry_deployment": "dep", "foundry_version": "ver", "adopted_retrieval": {"mode": "semantic", "size": 192, "depth": 50, "field": "tuned_vector"}},
                    save=Mock(),
                )
                run_m1.attempt.mkdir()
                exp = demos.ab_experiment_contract(run_m1)
                sessions = [{"status": "COMPLETED", "query_id": questions[i]["query_id"], "outcome": {"status": "COMPLETED", "query_id": questions[i]["query_id"], "arm": "A" if i % 2 == 0 else "B"}} for i in range(4)]
                obs = run_m1.path / "ab-observations.json"
                core.write(obs, {"experiment_contract_sha256": exp["sha256"], "sessions": sessions})
                run_m1.state["ab_observations"] = {"path": str(obs), "sha256": core.digest(obs)}
                for name in ("ab-exposures.jsonl", "ab-outcomes.jsonl", "rag-ab-review.jsonl"):
                    (run_m1.path / name).write_text("")
                reviewed = {"rows": [s["outcome"] for s in sessions], "by_variant": {"A": {"manual_answer_support": 0.5}, "B": {"manual_answer_support": 0.75}}}
                azure = Mock()
                azure.track.return_value = {}
                with patch.object(demos, "Azure", return_value=azure), patch.object(demos, "manual_review", return_value=reviewed), patch.object(demos, "summarize", return_value={}):
                    m1_rep = demos.rag_ab(run_m1, 3)
                self.assertEqual(m1_rep["decision"], "COLLECT_MORE_EVIDENCE")
                self.assertEqual(m1_rep["retained_baseline_settings"]["size"], 64)
                self.assertEqual(m1_rep["retained_baseline_settings"]["field"], "mini_vector")
                self.assertEqual(m1_rep["retained_baseline_settings"]["policy_filter"], "current")

                # M2-D1 REJECT candidate keeps baseline and blocks tuned_vector in M3
                emb_attempt = root / "m2d1_rej"
                emb_attempt.mkdir()
                emb_run = SimpleNamespace(
                    state={"run_id": "M2D1-REJ"},
                    attempt=emb_attempt,
                    config={"adopted_retrieval": {"mode": "vector", "size": 64, "depth": 10, "cutoff": None, "weight": 1.0, "k": 5, "policy_filter": "current", "field": "mini_vector"}},
                    previous=lambda n: {"job_name": "j-rej", "output_path": temp, "result_sha256": "abc"},
                )
                sweep_calls = []
                def fake_sweep(a, variants, **kwargs):
                    sweep_calls.append(variants)
                    if "tuned" in variants:
                        return {"variants": {"tuned": {"ndcg_at_k": 0.4}}}
                    return {"variants": {"minilm": {"ndcg_at_k": 0.6}, "bge": {"ndcg_at_k": 0.7}}}
                with patch.object(demos, "Azure", return_value=azure), patch.object(demos, "index_tuned_checkpoint", return_value=Mock()), patch.object(demos, "sweep", side_effect=fake_sweep):
                    rej_rep = demos.embedding_train(emb_run, 3)
                self.assertEqual(rej_rep["decision"], "REJECT")
                self.assertEqual(rej_rep["retrieval_decision_receipt"]["decision"], "RETAIN_BASELINE")
                self.assertIsNone(rej_rep["retrieval_decision_receipt"]["tuned_checkpoint_id"])

                # Attempting tuned_vector downstream after REJECT fails
                bad_m3 = SimpleNamespace(
                    config={"adopted_retrieval": {"mode": "vector", "size": 64, "depth": 10, "policy_filter": "current", "field": "tuned_vector"}},
                    spec={},
                    dependency=lambda *a: {"decision": "ADOPT", "checkpoint_artifact": {"job_name": "j-rej"}},
                )
                azure.c = bad_m3.config
                with self.assertRaisesRegex(core.Hold, "does not match retained retrieval decision receipt"):
                    demos.prepare_retrieval(SimpleNamespace(c=bad_m3.config, run=bad_m3, prepare_index=Mock()))

                # M2-D1 ADOPT passes exact non-default controls and preserves tuned_checkpoint_id for M3
                emb_attempt2 = root / "m2d1_ok"
                emb_attempt2.mkdir()
                emb_run2 = SimpleNamespace(
                    state={"run_id": "M2D1-OK"},
                    attempt=emb_attempt2,
                    config={"adopted_retrieval": {"mode": "vector", "size": 64, "depth": 15, "cutoff": 0.42, "weight": 1.5, "k": 4, "policy_filter": "current", "field": "tuned_vector"}},
                    previous=lambda n: {"job_name": "j-adopt", "output_path": temp, "result_sha256": "xyz"},
                )
                # First update M1 receipt controls to match M2-D1 non-default controls for continuity check
                m1_rep_file = m1_dir / "step3" / "m1-demo3-measured-evidence.json"
                core.record_retrieval_decision_receipt(run_m1, "COLLECT_MORE_EVIDENCE", {"mode": "vector", "size": 64, "depth": 15, "cutoff": 0.42, "weight": 1.5, "k": 4, "policy_filter": "current", "field": "mini_vector"}, source_demo="m1-demo3")
                sweep_calls.clear()
                with patch.object(demos, "Azure", return_value=azure), patch.object(demos, "index_tuned_checkpoint", return_value=Mock()), patch.object(demos, "sweep", side_effect=[
                    {"variants": {"minilm": {"ndcg_at_k": 0.5}, "bge": {"ndcg_at_k": 0.6}}},
                    {"variants": {"tuned": {"ndcg_at_k": 0.85}}},
                ]):
                    ok_rep = demos.embedding_train(emb_run2, 3)
                self.assertEqual(ok_rep["decision"], "ADOPT")
                rec2 = ok_rep["retrieval_decision_receipt"]
                self.assertEqual(rec2["tuned_checkpoint_id"], "j-adopt")
                self.assertEqual(rec2["settings"]["cutoff"], 0.42)
                self.assertEqual(rec2["settings"]["weight"], 1.5)
                self.assertEqual(rec2["settings"]["k"], 4)
                self.assertEqual(rec2["settings"]["policy_filter"], "current")
                self.assertEqual(rec2["field_transition"], "mini_vector -> tuned_vector")

                # M3 model_deploy blocks missing retrieval_provenance
                bad_deploy = SimpleNamespace(dependency=lambda *a: {"decision": "PASS"})
                with patch.object(demos, "Azure", return_value=azure), self.assertRaisesRegex(core.Hold, "verified upstream retrieval receipt"):
                    demos.model_deploy(bad_deploy, 1)

    def test_sf04_model_substitution_approval_and_identity_mismatch_rejection(self):
        from ai300 import cli
        from ai300.azure import Azure
        contract = core.read(core.ROOT / "course-contract.json")
        approval = contract["model_substitution_approval"]
        self.assertEqual(approval["status"], "OWNER_APPROVED_SUBSTITUTION")
        self.assertEqual(approval["approved_by"], "Rupesh Tiwari")
        self.assertEqual(approval["canonical_outline_model"], "gpt-5.6-luna")
        self.assertEqual(approval["configured_deployment_model"], "gpt-5.4-mini")
        self.assertTrue(approval["require_deployment_identity_match"])

        # check_config rejects mismatched version for gpt-5.4-mini
        base_cfg = core.read(core.ROOT / "config.example.json")
        for k in list(base_cfg):
            if isinstance(base_cfg[k], str) and "REPLACE" in base_cfg[k]:
                base_cfg[k] = "offline-val"
        base_cfg["model_revisions"] = {m: "a" * 40 for m in base_cfg["model_revisions"]}
        base_cfg["foundry_model"] = "gpt-5.4-mini"
        base_cfg["foundry_version"] = "2099-01-01"
        with tempfile.TemporaryDirectory() as temp:
            cfg_p = Path(temp) / "config.local.json"
            core.write(cfg_p, base_cfg)
            with patch.object(cli, "config_path", return_value=cfg_p), patch("importlib.util.find_spec", return_value=object()), patch("ai300.versioning.client_versions", return_value={}):
                with self.assertRaisesRegex(core.Hold, "not approved in app/course-contract.json"):
                    cli.check_config("m1-demo3")
            # Even an arbitrary unapproved pair (e.g. gpt-4o) is rejected by check_config
            base_cfg["foundry_model"] = "gpt-4o"
            base_cfg["foundry_version"] = "2024-08-06"
            core.write(cfg_p, base_cfg)
            with patch.object(cli, "config_path", return_value=cfg_p), patch("importlib.util.find_spec", return_value=object()), patch("ai300.versioning.client_versions", return_value={}):
                with self.assertRaisesRegex(core.Hold, "not approved in app/course-contract.json"):
                    cli.check_config("m1-demo3")

        # Azure.generate rejects deployment readback model/version mismatch AND unapproved matching pairs
        run = SimpleNamespace(config={"foundry_resource_id": "/f", "foundry_deployment": "dep", "foundry_model": "gpt-5.4-mini", "foundry_version": "2026-03-17"})
        az = Azure(run)
        az.arm = Mock(return_value={"properties": {"model": {"name": "gpt-5.4-mini", "version": "wrong-ver"}}})
        fake_modules = {"openai": SimpleNamespace(OpenAI=Mock()), "azure": SimpleNamespace(identity=SimpleNamespace(get_bearer_token_provider=Mock())), "azure.identity": SimpleNamespace(get_bearer_token_provider=Mock())}
        with patch.dict("sys.modules", fake_modules), self.assertRaisesRegex(core.Hold, "Foundry deployment does not match frozen model/version"):
            az.generate("Q", [])
        unapproved_run = SimpleNamespace(config={"foundry_resource_id": "/f", "foundry_deployment": "dep", "foundry_model": "gpt-4o", "foundry_version": "2024-08-06"})
        az2 = Azure(unapproved_run)
        az2.arm = Mock(return_value={"properties": {"model": {"name": "gpt-4o", "version": "2024-08-06"}}})
        with patch.dict("sys.modules", fake_modules), self.assertRaisesRegex(core.Hold, "not approved in app/course-contract.json"):
            az2.generate("Q", [])


    def test_m1_d3_to_m2_d1_to_m3_d1_auto_propagates_verified_size_64_handoff(self):
        cfg_example = core.read(core.ROOT / "config.example.json")
        self.assertEqual(cfg_example["adopted_retrieval"]["size"], 64)
        self.assertEqual(cfg_example["adopted_retrieval"]["mode"], "vector")
        self.assertEqual(cfg_example["adopted_retrieval"]["depth"], 10)
        self.assertEqual(cfg_example["adopted_retrieval"]["field"], "mini_vector")
        self.assertEqual(core.normalize_retrieval_settings({})["size"], 64)

        for initial_size in (64, 128):
            with self.subTest(initial_size=initial_size), tempfile.TemporaryDirectory() as temp:
                troot = Path(temp)
                cfg_file = troot / "config.local.json"
                receipt_file = troot / ".state" / "retrieval-decision-receipt.json"
                base_cfg = copy.deepcopy(cfg_example)
                for k in list(base_cfg):
                    if isinstance(base_cfg[k], str) and "REPLACE" in base_cfg[k]:
                        base_cfg[k] = "offline-val"
                base_cfg["model_revisions"] = {m: "b" * 40 for m in base_cfg["model_revisions"]}
                base_cfg["adopted_retrieval"]["size"] = initial_size
                core.write(cfg_file, base_cfg)

                fake_hashes = {"synthetic": "hash-v1"}
                with (
                    patch.object(core, "config_path", return_value=cfg_file),
                    patch.object(core, "retrieval_receipt_path", return_value=receipt_file),
                    patch.object(core, "source_hashes", return_value=fake_hashes),
                    patch.object(core, "evidence_root", return_value=troot / "evidence") if hasattr(core, "evidence_root") else patch.object(core, "append_command_log", return_value=troot / "cmd.log"),
                ):
                    # Redirect evidence + .state pointer under temp dir so repo tree stays clean
                    import shutil
                    (troot / "configs").mkdir(exist_ok=True)
                    for cfile in (Path(__file__).resolve().parents[1] / "configs").glob("*.json"):
                        (troot / "configs" / cfile.name).write_text(cfile.read_text())
                    if not (troot / "data").exists():
                        shutil.copytree(Path(__file__).resolve().parents[1] / "data", troot / "data")
                    with patch.object(core, "ROOT", troot):
                        run_m1 = core.Run("m1-demo3", create=True)
                        run_m1.state["steps"] = {
                            "1": {"report": str(run_m1.path / "s1.json"), "sha256": "0" * 64},
                            "2": {"report": str(run_m1.path / "s2.json"), "sha256": "0" * 64},
                        }
                        run_m1.save()

                        run_m1.begin(3)
                        exp = demos.ab_experiment_contract(run_m1)
                        questions = demos.validation()
                        sessions = [
                            {
                                "status": "COMPLETED",
                                "query_id": questions[i % len(questions)]["query_id"],
                                "outcome": {"status": "COMPLETED", "query_id": questions[i % len(questions)]["query_id"], "arm": "A" if i % 2 == 0 else "B"},
                            }
                            for i in range(run_m1.spec["sessions"])
                        ]
                        obs = run_m1.path / "ab-observations.json"
                        core.write(obs, {"experiment_contract_sha256": exp["sha256"], "sessions": sessions})
                        run_m1.state["ab_observations"] = {"path": str(obs), "sha256": core.digest(obs)}
                        for name in ("ab-exposures.jsonl", "ab-outcomes.jsonl", "rag-ab-review.jsonl"):
                            (run_m1.path / name).write_text("")
                        reviewed = {"rows": [s["outcome"] for s in sessions], "by_variant": {"A": {"manual_answer_support": 0.5}, "B": {"manual_answer_support": 0.6}}}
                        azure = Mock()
                        azure.track.return_value = {}
                        with (
                            patch.object(demos, "Azure", return_value=azure),
                            patch.object(demos, "manual_review", return_value=reviewed),
                            patch.object(demos, "summarize", return_value={}),
                            patch.object(core, "append_command_log", return_value=troot / "m1.log"),
                        ):
                            m1_rep = demos.rag_ab(run_m1, 3)
                            run_m1.complete(3, m1_rep)

                        # 1) config.local.json automatically received M1-D3 retained chunk size 64!
                        propagated_after_m1 = core.read(cfg_file)["adopted_retrieval"]
                        self.assertEqual(propagated_after_m1["size"], 64)
                        self.assertEqual(propagated_after_m1["mode"], "vector")
                        self.assertEqual(propagated_after_m1["depth"], 10)
                        self.assertEqual(propagated_after_m1["field"], "mini_vector")
                        self.assertEqual(propagated_after_m1["policy_filter"], "all")
                        m1_receipt = core.read_verified_retrieval_receipt()
                        self.assertEqual(m1_receipt["settings"]["size"], 64)

                        # 2) Even if config.local.json were reverted to 128 before M2-D1 lab-up, Run("m2-demo1", create=True) auto-propagates 64 before snapshot!
                        if initial_size == 128:
                            stale_cfg = core.read(cfg_file)
                            stale_cfg["adopted_retrieval"]["size"] = 128
                            core.write(cfg_file, stale_cfg)

                        with patch.object(core, "ROOT", troot):
                            run_m2 = core.Run("m2-demo1", create=True)
                            self.assertEqual(run_m2.config["adopted_retrieval"]["size"], 64)
                            self.assertEqual(core.read(cfg_file)["adopted_retrieval"]["size"], 64)

                            # Fast-forward M2-D1 steps 1 & 2, then execute Step 3 (ADOPT tuned_vector)
                            ckpt_dir = troot / "ckpt"
                            ckpt_dir.mkdir(exist_ok=True)
                            (ckpt_dir / "model.safetensors").write_bytes(b"ckpt")
                            s2_rep = {"job_name": "emb-job-64", "output_path": str(ckpt_dir), "result_sha256": "c" * 64}
                            s2_path = run_m2.path / "s2.json"
                            core.write(s2_path, s2_rep)
                            run_m2.state["steps"] = {
                                "1": {"report": str(s2_path), "sha256": core.digest(s2_path)},
                                "2": {"report": str(s2_path), "sha256": core.digest(s2_path)},
                            }
                            run_m2.save()
                            run_m2.begin(3)
                            swept = []
                            def capture_sweep(a_arg, variants, **kw):
                                swept.append(variants)
                                if "tuned" in variants:
                                    return {"variants": {"tuned": {"ndcg_at_k": 0.88}}}
                                return {"variants": {"minilm": {"ndcg_at_k": 0.55}, "bge": {"ndcg_at_k": 0.62}}}
                            with (
                                patch.object(demos, "Azure", return_value=azure),
                                patch.object(demos, "index_tuned_checkpoint", return_value=Mock()),
                                patch.object(demos, "sweep", side_effect=capture_sweep),
                                patch.object(core, "append_command_log", return_value=troot / "m2.log"),
                            ):
                                m2_rep = demos.embedding_train(run_m2, 3)
                                run_m2.complete(3, m2_rep)

                            # Verify all 3 embedding fields in M2-D1 used chunk size 64
                            self.assertEqual(swept[0]["minilm"]["size"], 64)
                            self.assertEqual(swept[0]["bge"]["size"], 64)
                            self.assertEqual(swept[1]["tuned"]["size"], 64)
                            self.assertEqual(m2_rep["retrieval_decision_receipt"]["baseline_receipt_sha256"], m1_receipt["evidence_sha256"])

                            # 3) config.local.json automatically received M2-D1 ADOPT tuned_vector + size 64 for Module 3!
                            cfg_after_m2 = core.read(cfg_file)
                            self.assertEqual(cfg_after_m2["adopted_retrieval"]["size"], 64)
                            self.assertEqual(cfg_after_m2["adopted_retrieval"]["field"], "tuned_vector")

                            # Record runs.m2-demo1 dependency and verify M3-D1 Run(create=True) + model_evaluate Step 1 passes with zero manual adopted_retrieval edits
                            cfg_after_m2["runs"]["m2-demo1"] = str(run_m2.path)
                            core.write(cfg_file, cfg_after_m2)
                            run_m3 = core.Run("m3-demo1", create=True)
                            self.assertEqual(run_m3.config["adopted_retrieval"]["size"], 64)
                            self.assertEqual(run_m3.config["adopted_retrieval"]["field"], "tuned_vector")
                            # Verify Run.dependency("m2-demo1", 3) succeeds cleanly across field transition mini_vector -> tuned_vector
                            dep_m2 = run_m3.dependency("m2-demo1", 3)
                            self.assertEqual(dep_m2["decision"], "ADOPT")


if __name__=='__main__':unittest.main()
