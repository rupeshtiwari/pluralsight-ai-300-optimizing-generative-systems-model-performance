"""Small, dependency-free evidence, split and metric primitives."""
from __future__ import annotations
import hashlib, json, math, os, statistics, time, uuid
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parent
def config_path():
    p = ROOT.parent / 'config.local.json'
    return p if p.exists() else ROOT / 'config.local.json'
class Hold(RuntimeError):
    """A missing prerequisite or failed gate; never a successful observation."""
def require(condition, message):
    if not condition: raise Hold(message)
def read(path): return json.loads(Path(path).read_text())
def write(path, value):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, indent=2, ensure_ascii=False, default=str)+'\n')
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def object_hash(value): return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def uid(): return datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'-'+uuid.uuid4().hex[:8]
def jsonl(path): return [json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]
def write_jsonl(path, rows):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
def source_hashes():
    repo_root=ROOT.parent
    paths=[ROOT/'course-contract.json']
    for name in ('requirements-client.txt','config.example.json'):
        paths.append(ROOT/name)
    for folder in ('ai300','jobs','serving','configs','data','environments','scripts'):
        paths += [p for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in str(p)]
    out={str(p.relative_to(ROOT)):digest(p) for p in sorted(set(paths))}
    for p in sorted(repo_root.glob('module*/demo*-*/scripts/*.sh')):
        out[str(p.relative_to(repo_root))]=digest(p)
    return out
def cosine_from_score(score, mode='vector'):
    require(mode=='vector', 'Cosine conversion applies only to one pure cosine vector query, never BM25/RRF/semantic scores.')
    require(1/3-1e-6 <= score <= 1+1e-6, 'Invalid transformed cosine score.')
    return 2-1/score

def retrieval_metrics(rows, query, k=5):
    # Multiple chunks of one source must not earn repeated relevance credit.
    sources=list(dict.fromkeys(x['source_id'] for x in rows[:k])); grades=query['relevance']
    relevant={s for s,g in grades.items() if g>0}
    dcg=sum((2**grades.get(s,0)-1)/math.log2(i+2) for i,s in enumerate(sources))
    ideal=sum((2**g-1)/math.log2(i+2) for i,g in enumerate(sorted(grades.values(),reverse=True)[:k]))
    support=query['support'].casefold()
    return {'recall_at_k':len(relevant.intersection(sources))/len(relevant),
            'ndcg_at_k':dcg/ideal if ideal else 0,
            'boundary_failure':int(not any(support in x['content'].casefold() for x in rows[:k])),
            'k':k}

def answer_metrics(raw, q):
    # Narrow labeled checks, not an LLM judge or universal groundedness measure.
    try: response=json.loads(raw) if isinstance(raw,str) else raw
    except (ValueError, TypeError): response={}
    valid=isinstance(response,dict) and isinstance(response.get('answer'),str) and isinstance(response.get('source_ids'),list) and all(isinstance(s,str) and s for s in response.get('source_ids',[]))
    answer=response.get('answer','').casefold() if valid else ''
    correctness=valid and all(x.casefold() in answer for x in q['required_terms']) and not any(x.casefold() in answer for x in q.get('forbidden_terms',[]))
    citations=set(response.get('source_ids',[])) if valid else set()
    expected=set(q.get('relevance',{}))
    # Conservative proxy: all reference conditions must survive verbatim normalization.
    # This can reject valid paraphrases; a separate human semantic gate handles support.
    import re
    normalize=lambda t:' '.join(re.findall(r'\w+',t.casefold()))
    reference=q.get('response',{}).get('answer',q.get('support',''))
    supported=correctness and bool(reference) and normalize(answer)==normalize(reference) and citations==expected
    return {'correctness':int(correctness),'answer_support_proxy':int(supported),'schema_validity':int(valid)}

def summarize(rows):
    require(bool(rows),'Empty results cannot establish quality.')
    keys=('recall_at_k','ndcg_at_k','boundary_failure','correctness','answer_support_proxy','manual_correctness','manual_answer_support','schema_validity','latency_ms','output_tokens')
    out={'n':len(rows)}
    for k in keys:
        vals=[r[k] for r in rows if k in r]
        if vals: out[k]=statistics.mean(vals)
    times=sorted(r['latency_ms'] for r in rows if 'latency_ms' in r)
    if times: out['p95_latency_ms']=times[max(0,math.ceil(.95*len(times))-1)]
    out['by_query_type']={t:{k:statistics.mean([r[k] for r in rows if r.get('query_type')==t and k in r]) for k in keys if any(r.get('query_type')==t and k in r for r in rows)} for t in sorted({r.get('query_type','unknown') for r in rows})}
    return out

def assignment(session, salt='ai300-ab-v1'):
    return 'A' if int(hashlib.sha256((salt+session).encode()).hexdigest(),16)%2==0 else 'B'
def validate_splits():
    docs=jsonl(ROOT/'data/corpus.jsonl'); queries=jsonl(ROOT/'data/queries.jsonl')
    by_id={d['source_id']:d for d in docs}; groups={}
    require(len(by_id)==len(docs),'Duplicate source IDs.')
    for d in docs:
        group=d['source_group']; require(group not in groups or groups[group]==d['split'],'Source-group leakage.')
        groups[group]=d['split']
    policy_groups={}
    for d in docs:
        if 'error_code' not in d: continue  # Existing single-version policies are current by dataset contract.
        require(isinstance(d['error_code'],str) and bool(d['error_code']),'Error code must be nonempty text.')
        require(type(d.get('is_current')) is bool,'Versioned error policies require explicit is_current.')
        require(isinstance(d.get('version'),str) and d['version'].isdigit(),'Policy version must be a positive integer string.')
        require(int(d['version'])>0,'Policy version must be positive.')
        policy_groups.setdefault(d['error_code'],[]).append(d)
    for code,versions in policy_groups.items():
        require(len({d['source_group'] for d in versions})==1,'Policy versions must share one source group.')
        require(len({d['version'] for d in versions})==len(versions),'Duplicate policy version.')
        current=[d for d in versions if d['is_current']]
        require(len(current)==1,'Each error policy needs exactly one current version.')
        require(int(current[0]['version'])==max(int(d['version']) for d in versions),'Current policy must be the newest supplied version.')
    for q in queries:
        require(q['split'] in ('train','validation','test'),'Unknown split.')
        for source in q['relevance']:
            require(source in by_id and by_id[source]['split']==q['split'],'Query/source split leakage.')
            require(q['support'].casefold() in by_id[source]['text'].casefold(),'Support label not found in source.')
    return {'sources':len(docs),'queries':len(queries),'source_groups':len(groups),'split_hashes':{s:object_hash([q for q in queries if q['split']==s]) for s in ('train','validation','test')}}

class Run:
    def __init__(self, demo, create=False, cleanup_only=False):
        self.demo=demo; pointer=ROOT/'.state'/f'{demo}.json'
        if create:
            if demo in DOWNSTREAM_RETRIEVAL_DEMOS and retrieval_receipt_path().is_file():
                propagate_verified_retrieval_to_config()
            self.path=ROOT/'evidence'/demo/uid(); self.path.mkdir(parents=True,exist_ok=False)
            self.state={'demo':demo,'run_id':self.path.name,'started_at':now(),'steps':{},'resources':{}}
            write(self.path/'manifest.json',{'kind':'LIVE_AZURE_RUN_NOT_YET_EXECUTED','source_hashes':source_hashes(),'config_sha256':digest(config_path()),'created_at':now()})
            write(self.path/'config-snapshot.json',read(config_path())); self.save(); write(pointer,{'path':str(self.path)})
        else:
            require(pointer.exists(),f'Run {demo} lab-up.sh first.'); self.path=Path(read(pointer)['path']); self.state=read(self.path/'state.json')
            manifest=read(self.path/'manifest.json')
            if not cleanup_only: require(manifest['source_hashes']==source_hashes(),'Sources changed: start a new run; old proof is stale.')
            if not cleanup_only: require(manifest['config_sha256']==digest(config_path()),'Config changed: start a new run.')
        self.config=read(self.path/'config-snapshot.json'); self.spec=read(ROOT/'configs'/f'{demo}.json'); self.attempt=None
        if not cleanup_only: validate_demo_spec(demo,self.spec)
    def save(self): write(self.path/'state.json',self.state)
    def begin(self, n):
        require(str(n) not in self.state['steps'],'Completed steps are immutable: start a new lab run to repeat.')
        for prior in range(1,n): require(str(prior) in self.state['steps'],f'Complete step {prior} first.')
        self.attempt=self.path/f'step-{n}-{uuid.uuid4().hex[:8]}'; self.attempt.mkdir()
        return self.attempt
    def complete(self,n,report):
        report={'run_id':self.state['run_id'],'demo':self.demo,'step':n,'observed_at':now(),**report}
        report['artifact_hashes']=artifact_hashes(report)
        report_path=self.attempt/'report.json'
        write(report_path,report); self.state['steps'][str(n)]={'report':str(report_path),'sha256':digest(report_path)}; self.save()
        if isinstance(report.get('retrieval_decision_receipt'),dict) and n==3 and self.demo in ('m1-demo3','m2-demo1'):
            rec=report['retrieval_decision_receipt']
            rebound=rebind_receipt_source_report(rec,report_path)
            propagated=propagate_verified_retrieval_to_config()
            report['retrieval_decision_receipt']={**rebound,'propagated_to_config':bool(propagated)}
            report['artifact_hashes']=artifact_hashes(report)
            write(report_path,report); self.state['steps'][str(n)]={'report':str(report_path),'sha256':digest(report_path)}; self.save()
            rebind_receipt_source_report(report['retrieval_decision_receipt'],report_path)
        log_file=append_command_log(self.demo,self.state['run_id'],f'ai300.cli --demo {self.demo} step {n}',json.dumps(report,indent=2,default=str),0)
        if os.getenv('AI300_JSON_OUTPUT')=='1':
            print(json.dumps(report,indent=2,default=str)); print('Report:',self.attempt/'report.json')
        else:
            from .display import render_summary
            print(render_summary(f'AI-300 {self.demo} · Step {n} Complete',report,demo=self.demo,run_id=self.state['run_id'],source_sha=git_commit_sha(),report_path=str(self.attempt/'report.json'),log_path=str(log_file)))
    def previous(self,n):
        record=self.state['steps'][str(n)]; require(digest(record['report'])==record['sha256'],'Step report changed after capture.')
        result=read(record['report']); verify_artifacts(result); return result
    def raw(self,name,value):
        p=self.attempt/'raw'/f'{name}-{uuid.uuid4().hex[:6]}.json'; write(p,value); return str(p)
    def dependency(self, demo, step):
        path=self.config.get('runs',{}).get(demo)
        require(path,f'config.local.json runs.{demo} must name a retained genuine run folder.')
        folder=Path(path); folder=folder if folder.is_absolute() else ROOT/folder
        state=read(folder/'state.json'); require(state['demo']==demo,'Wrong dependency demo.')
        manifest=read(folder/'manifest.json'); require(manifest['source_hashes']==source_hashes(),'Dependency sources are stale; rerun affected Azure proof.')
        original=read(folder/'config-snapshot.json')
        require(consumed_config(original,demo)==consumed_config(self.config,demo),'Dependency consumed model/resource/environment configuration differs from this run.')
        require(str(step) in state['steps'],f'Dependency {demo} step {step} incomplete.')
        record=state['steps'][str(step)]; require(digest(record['report'])==record['sha256'],'Dependency report hash mismatch.')
        result=read(record['report']); verify_artifacts(result); return result


def artifact_hashes(value):
    found={}
    def visit(node):
        if isinstance(node,dict):
            for key,item in node.items():
                if (key in ('output_path','selected_output_path','bundle_path','data_path','generated_path','evidence_path') or (key=='review_path' and node.get('review_sha256'))) and isinstance(item,str):
                    path=Path(item)
                    if path.is_file(): found[str(path)]=digest(path)
                    elif path.is_dir():
                        for file in path.rglob('*'):
                            if file.is_file(): found[str(file)]=digest(file)
                elif key!='artifact_hashes': visit(item)
        elif isinstance(node,list):
            for item in node: visit(item)
    visit(value); return found

def verify_artifacts(report):
    for path,sha in report.get('artifact_hashes',{}).items():
        require(Path(path).is_file() and digest(path)==sha,'Required retained artifact changed or is missing: '+path)

def prepare_manual_review(run,name,rows):
    """Create a human rubric; never infer a reviewer's acceptance from automatic checks."""
    path=run.path/(name+'-review.jsonl')
    expected=[]
    for i,row in enumerate(rows):
        expected.append({'review_id':f"{row.get('variant',row.get('arm','candidate'))}:{row['query_id']}:{i}",'query_id':row['query_id'],'query_type':row['query_type'],'variant':row.get('variant',row.get('arm','candidate')),'response_sha256':object_hash(row['raw_response']),'raw_response':row['raw_response'],'question':row.get('question'),'supplied_context':row.get('supplied_context'),'reference_response':row.get('reference_response'),'generation_evidence':row.get('generation_evidence'),'review_evidence_sha256':object_hash({k:row.get(k) for k in ('raw_response','question','supplied_context','reference_response','generation_evidence')}),'correct':None,'supported':None,'reason':'','reviewer':''})
    if not path.exists(): write_jsonl(path,expected)
    return path,expected

def manual_review(run,name,rows):
    path,expected=prepare_manual_review(run,name,rows); reviews=jsonl(path)
    require(len(reviews)==len(expected),f'Manual review coverage differs: {path}')
    merged=[]
    for row,review,contract in zip(rows,reviews,expected):
        for key in ('review_id','query_id','query_type','variant','response_sha256','raw_response','question','supplied_context','reference_response','generation_evidence','review_evidence_sha256'):
            require(review.get(key)==contract[key],f'Manual review identity mismatch: {path}')
        require(isinstance(review.get('correct'),bool) and isinstance(review.get('supported'),bool) and review.get('reason','').strip() and review.get('reviewer','').strip(),f'Manual semantic review required in {path}: compare every answer and condition with its exact supplied_context/reference; fill correct, supported, reason, reviewer.')
        merged.append({**row,'manual_correctness':int(review['correct']),'manual_answer_support':int(review['supported'])})
    return {'review_path':str(path),'review_sha256':digest(path),'rows':merged,'summary':{key:statistics.mean(r[key] for r in merged) for key in ('manual_correctness','manual_answer_support')},'by_variant':{v:{key:statistics.mean(r[key] for r in merged if r.get('variant',r.get('arm','candidate'))==v) for key in ('manual_correctness','manual_answer_support')} for v in {r.get('variant',r.get('arm','candidate')) for r in merged}},'by_query_type':{t:{key:statistics.mean(r[key] for r in merged if r['query_type']==t) for key in ('manual_correctness','manual_answer_support')} for t in {r['query_type'] for r in merged}}}


def consumed_config(config,demo):
    """Compare only configuration actually consumed by the prerequisite exercise."""
    workspace=['subscription_id','resource_group','workspace']
    search=['search_endpoint','search_index','search_resource_id']
    foundry=['foundry_endpoint','foundry_resource_id','foundry_deployment','foundry_model','foundry_version']
    training=['cpu_compute','training_environment']
    endpoint=['endpoint','baseline_deployment','candidate_deployment','serving_environment','endpoint_instance_type']
    names={'m1-demo1':workspace+search,'m1-demo2':workspace+search,'m1-demo3':workspace+search+foundry,'m2-demo1':workspace+training+search+['adopted_retrieval'],'m2-demo2':workspace+foundry,'m2-demo3':workspace+training,'m2-demo4':workspace+training,'m3-demo1':workspace+training+search+['adopted_retrieval'],'m3-demo2':workspace+endpoint,'m3-demo3':workspace+endpoint+search+['adopted_retrieval'],'m3-demo4':workspace+endpoint+search+['adopted_retrieval','monitor_action_group_id']}[demo]
    result={key:config.get(key) for key in names}
    if demo=='m2-demo1':
        norm=normalize_retrieval_settings(config.get('adopted_retrieval'))
        result['adopted_retrieval']={k:norm[k] for k in ('size','depth','cutoff','weight','k','policy_filter')}
    elif 'adopted_retrieval' in result:
        result['adopted_retrieval']=normalize_retrieval_settings(config.get('adopted_retrieval'))
    if demo!='m2-demo2':
        models=['sentence-transformers/all-MiniLM-L6-v2','BAAI/bge-small-en-v1.5'] if demo.startswith('m1') or demo in ('m2-demo1','m3-demo1','m3-demo3','m3-demo4') else ['Qwen/Qwen3-0.6B']
        if demo in ('m3-demo1','m3-demo3','m3-demo4'): models=models+['Qwen/Qwen3-0.6B']
        result['model_revisions']={model:config.get('model_revisions',{}).get(model) for model in models}
    return result


def validate_demo_spec(demo,spec):
    require(spec.get('policy_filter','all') in ('all','current'),'policy_filter must be all or current.')
    if demo=='m1-demo1':
        require(spec.get('chunk_sizes')==[64,128,192],'The approved comparison requires chunk_sizes [64,128,192].')
        require(isinstance(spec.get('overlap_tokens'),int) and 0<=spec['overlap_tokens']<64,'Overlap must be an integer from 0 to 63 tokens.')
    if demo=='m1-demo2': require(spec.get('semantic_candidates')==50,'The approved semantic comparison requests 50 vector candidates.')
    if demo=='m1-demo3':
        require(type(spec.get('sessions')) is int and spec['sessions']>0,'Declare a positive fixed A/B session count.')
        require(spec.get('primary_metric')=='manual_answer_support','The primary metric must be manual_answer_support, declared before the experiment.')
        require(spec.get('stop_rule')=='fixed_sessions_no_early_efficacy','Declare fixed_sessions_no_early_efficacy before the experiment.')
    if demo=='m2-demo2': require(spec.get('manual_review_required') is True,'Manual acceptance of synthetic examples is a required gate.')
    if demo=='m3-demo2': require(type(spec.get('traffic')) is int and spec['traffic']==0,'A newly deployed candidate must receive zero routed traffic.')
    if demo=='m2-demo3': require(spec.get('batch_size')==1,'The bounded CPU loop implements batch_size=1; revise code and its evidence before changing it.')

    if demo in ('m1-demo1','m1-demo2'):
        require(isinstance(spec.get('latency_budget_ms'),(int,float)) and spec['latency_budget_ms']>0,'Declare a positive latency budget before comparison.')
    if demo in ('m3-demo1','m3-demo3','m3-demo4'):
        minimums=spec.get('minimum_by_query_type',{})
        require(set(minimums)=={'general','exact_identifier','paraphrase'} and all(type(n) is int and n>0 for n in minimums.values()),'Declare positive minimum samples for every query type.')
    if demo in ('m3-demo3','m3-demo4'):
        resources=spec.get('resource_gates',{})
        require(set(resources)=={'CpuUtilizationPercentage','CpuMemoryUtilizationPercentage'} and all(isinstance(n,(int,float)) and 0<n<=100 for n in resources.values()),'Declare CPU and memory percentage ceilings.')
    if demo in ('m3-demo3','m3-demo4'):
        require(type(spec.get('minimum_observation_seconds')) is int and spec['minimum_observation_seconds']>=120 and type(spec.get('max_observation_requests')) is int and spec['max_observation_requests']>0,'Declare at least120seconds and a bounded request budget for attributable metric windows.')
    if demo=='m3-demo3': require(type(spec.get('request_timeout_ms')) is int and 0<spec['request_timeout_ms']<=180000,'Declare the frozen endpoint timeout in milliseconds.')
    if demo=='m3-demo4': require(type(spec.get('max_requests')) is int and spec['max_requests']>=spec['requests']>0,'Declare a bounded canary request budget.')


def index_layout_version(config,spec):
    return object_hash({'corpus':jsonl(ROOT/'data/corpus.jsonl'),'chunk_sizes':spec.get('chunk_sizes',[64,128,192]),'overlap_tokens':spec.get('overlap_tokens',16),'encoder_revisions':{name:config['model_revisions'][name] for name in ('sentence-transformers/all-MiniLM-L6-v2','BAAI/bge-small-en-v1.5')}})


DOWNSTREAM_RETRIEVAL_DEMOS = ("m2-demo1", "m3-demo1", "m3-demo3", "m3-demo4")


def retrieval_receipt_path():
    return ROOT / ".state" / "retrieval-decision-receipt.json"


def normalize_retrieval_settings(settings):
    settings = settings or {}
    cutoff = settings.get("cutoff", None)
    if cutoff is not None:
        cutoff = float(cutoff)
    weight = settings.get("weight", 1.0)
    weight = float(weight) if weight is not None else 1.0
    return {
        "mode": settings.get("mode", "vector"),
        "size": int(settings.get("size", 64)),
        "depth": int(settings.get("depth", 10)),
        "field": settings.get("field", "mini_vector"),
        "cutoff": cutoff,
        "weight": weight,
        "k": int(settings.get("k", 5)),
        "policy_filter": settings.get("policy_filter", "all"),
    }


def _receipt_digest_input(
    *,
    schema_version,
    source_demo,
    run_id,
    source_run_id,
    source_report_path,
    source_report_sha256,
    decision,
    settings,
    tuned_checkpoint_id,
    baseline_receipt_sha256,
    field_transition,
    synthetic_sessions_are_not_real_user_uplift,
    evidence,
):
    return {
        "schema_version": schema_version,
        "source_demo": source_demo,
        "run_id": run_id,
        "source_run_id": source_run_id,
        "source_report_path": source_report_path,
        "source_report_sha256": source_report_sha256,
        "decision": decision,
        "settings": normalize_retrieval_settings(settings),
        "tuned_checkpoint_id": tuned_checkpoint_id,
        "baseline_receipt_sha256": baseline_receipt_sha256,
        "field_transition": field_transition,
        "synthetic_sessions_are_not_real_user_uplift": bool(
            synthetic_sessions_are_not_real_user_uplift
        ),
        "evidence": evidence or {},
    }


def rebind_receipt_source_report(receipt_info, report_path):
    path = retrieval_receipt_path()
    if not path.exists():
        return None
    receipt = read(path)
    rpath = Path(report_path)
    require(rpath.is_file(), f"Missing measured source report: {rpath}")
    rsha = digest(rpath)
    digest_input = _receipt_digest_input(
        schema_version=receipt.get("schema_version", 2),
        source_demo=receipt.get("source_demo"),
        run_id=receipt.get("run_id"),
        source_run_id=receipt.get("source_run_id", receipt.get("run_id")),
        source_report_path=str(rpath),
        source_report_sha256=rsha,
        decision=receipt.get("decision"),
        settings=receipt.get("settings"),
        tuned_checkpoint_id=receipt.get("tuned_checkpoint_id"),
        baseline_receipt_sha256=receipt.get("baseline_receipt_sha256"),
        field_transition=receipt.get("field_transition"),
        synthetic_sessions_are_not_real_user_uplift=receipt.get(
            "synthetic_sessions_are_not_real_user_uplift", True
        ),
        evidence=receipt.get("evidence", {}),
    )
    updated = {
        **digest_input,
        "evidence_sha256": object_hash(digest_input),
        "recorded_at": receipt.get("recorded_at", now()),
        "bound_at": now(),
    }
    write(path, updated)
    return {**updated, "receipt_path": str(path)}


def record_retrieval_decision_receipt(
    run,
    decision,
    settings,
    evidence=None,
    *,
    source_demo="m1-demo3",
    source_report_path=None,
    source_report_sha256=None,
    tuned_checkpoint_id=None,
    baseline_receipt_sha256=None,
    field_transition=None,
    synthetic_sessions_are_not_real_user_uplift=True,
):
    require(
        decision in ("ADOPT", "RETAIN_BASELINE", "COLLECT_MORE_EVIDENCE"),
        f"Invalid retrieval decision: {decision}",
    )
    normalized = normalize_retrieval_settings(settings)
    if decision == "ADOPT" and normalized.get("field") == "tuned_vector":
        require(
            isinstance(tuned_checkpoint_id, str) and bool(tuned_checkpoint_id.strip()),
            "Cannot ADOPT tuned_vector without a measured tuned_checkpoint_id.",
        )
    run_id = (getattr(run, "state", None) or {}).get("run_id", "UNKNOWN")
    rpath = source_report_path
    rsha = source_report_sha256
    if rpath is None:
        base_dir = getattr(run, "attempt", None) or getattr(run, "path", None)
        if base_dir is not None:
            candidate = Path(base_dir) / f"{source_demo}-measured-evidence.json"
            write(
                candidate,
                {
                    "source_demo": source_demo,
                    "source_run_id": run_id,
                    "decision": decision,
                    "settings": normalized,
                    "tuned_checkpoint_id": tuned_checkpoint_id,
                    "baseline_receipt_sha256": baseline_receipt_sha256,
                    "field_transition": field_transition,
                    "evidence": evidence or {},
                    "recorded_at": now(),
                },
            )
            rpath = str(candidate)
            rsha = digest(candidate)
    if rpath is not None and rsha is None:
        require(Path(rpath).is_file(), f"Measured source report does not exist: {rpath}")
        rsha = digest(rpath)
    require(
        bool(rpath) and bool(rsha),
        "Cannot record a verified retrieval receipt without measured source_report_path and source_report_sha256.",
    )
    digest_input = _receipt_digest_input(
        schema_version=2,
        source_demo=source_demo,
        run_id=run_id,
        source_run_id=run_id,
        source_report_path=str(rpath),
        source_report_sha256=str(rsha),
        decision=decision,
        settings=normalized,
        tuned_checkpoint_id=tuned_checkpoint_id,
        baseline_receipt_sha256=baseline_receipt_sha256,
        field_transition=field_transition,
        synthetic_sessions_are_not_real_user_uplift=synthetic_sessions_are_not_real_user_uplift,
        evidence=evidence or {},
    )
    receipt = {
        **digest_input,
        "evidence_sha256": object_hash(digest_input),
        "recorded_at": now(),
    }
    path = retrieval_receipt_path()
    write(path, receipt)
    return {**receipt, "receipt_path": str(path)}


def read_verified_retrieval_receipt():
    path = retrieval_receipt_path()
    require(
        path.is_file(),
        "Missing measured upstream retrieval decision receipt (.state/retrieval-decision-receipt.json).",
    )
    receipt = read(path)
    require(
        receipt.get("decision")
        in ("ADOPT", "RETAIN_BASELINE", "COLLECT_MORE_EVIDENCE"),
        "Retrieval decision receipt has invalid decision.",
    )
    rpath = receipt.get("source_report_path")
    rsha = receipt.get("source_report_sha256")
    require(
        isinstance(rpath, str) and bool(rpath) and Path(rpath).is_file(),
        "Retrieval decision receipt references a missing or stale upstream source_report_path.",
    )
    require(
        digest(rpath) == rsha,
        "Upstream retrieval source_report_sha256 changed or is stale; rerun upstream retrieval proof.",
    )
    expected_hash = object_hash(
        _receipt_digest_input(
            schema_version=receipt.get("schema_version", 2),
            source_demo=receipt.get("source_demo"),
            run_id=receipt.get("run_id"),
            source_run_id=receipt.get("source_run_id", receipt.get("run_id")),
            source_report_path=rpath,
            source_report_sha256=rsha,
            decision=receipt.get("decision"),
            settings=receipt.get("settings"),
            tuned_checkpoint_id=receipt.get("tuned_checkpoint_id"),
            baseline_receipt_sha256=receipt.get("baseline_receipt_sha256"),
            field_transition=receipt.get("field_transition"),
            synthetic_sessions_are_not_real_user_uplift=receipt.get(
                "synthetic_sessions_are_not_real_user_uplift", True
            ),
            evidence=receipt.get("evidence", {}),
        )
    )
    require(
        receipt.get("evidence_sha256") == expected_hash,
        "Retrieval decision receipt hash mismatch; start a fresh retrieval run.",
    )
    return {**receipt, "receipt_path": str(path)}


def propagate_verified_retrieval_to_config(target_config_path=None):
    if not retrieval_receipt_path().is_file():
        return None
    verified = read_verified_retrieval_receipt()
    propagated = normalize_retrieval_settings(verified.get("settings"))
    cfg_file = Path(target_config_path) if target_config_path is not None else config_path()
    if cfg_file.is_file():
        cfg = read(cfg_file)
        if isinstance(cfg, dict):
            current = cfg.get("adopted_retrieval")
            if not isinstance(current, dict) or normalize_retrieval_settings(current) != propagated or current != propagated:
                write(cfg_file, {**cfg, "adopted_retrieval": propagated})
    return propagated


def verify_adopted_retrieval_receipt(
    run,
    config=None,
    *,
    require_verified=True,
    allow_field_transition=False,
    expected_checkpoint_id=None,
):
    path = retrieval_receipt_path()
    cfg = config if config is not None else (getattr(run, "config", None) or {})
    if not isinstance(cfg, dict):
        cfg = {}
    configured = cfg.get("adopted_retrieval")
    if not path.exists():
        require(
            not require_verified,
            "Missing measured upstream retrieval decision receipt (.state/retrieval-decision-receipt.json). Declared-only adopted_retrieval in config.local.json cannot be verified in Module 3.",
        )
        return {
            "status": "DECLARED_CONFIG_UNBOUND",
            "retrieval_provenance": "DECLARED_CONFIG_UNBOUND",
            "receipt_path": None,
            "configured_settings": normalize_retrieval_settings(configured)
            if isinstance(configured, dict) and configured
            else None,
        }
    receipt = read(path)
    require(
        receipt.get("decision")
        in ("ADOPT", "RETAIN_BASELINE", "COLLECT_MORE_EVIDENCE"),
        "Retrieval decision receipt has invalid decision.",
    )
    rpath = receipt.get("source_report_path")
    rsha = receipt.get("source_report_sha256")
    require(
        isinstance(rpath, str) and bool(rpath) and Path(rpath).is_file(),
        "Retrieval decision receipt references a missing or stale upstream source_report_path.",
    )
    require(
        digest(rpath) == rsha,
        "Upstream retrieval source_report_sha256 changed or is stale; rerun upstream retrieval proof.",
    )
    expected_hash = object_hash(
        _receipt_digest_input(
            schema_version=receipt.get("schema_version", 2),
            source_demo=receipt.get("source_demo"),
            run_id=receipt.get("run_id"),
            source_run_id=receipt.get("source_run_id", receipt.get("run_id")),
            source_report_path=rpath,
            source_report_sha256=rsha,
            decision=receipt.get("decision"),
            settings=receipt.get("settings"),
            tuned_checkpoint_id=receipt.get("tuned_checkpoint_id"),
            baseline_receipt_sha256=receipt.get("baseline_receipt_sha256"),
            field_transition=receipt.get("field_transition"),
            synthetic_sessions_are_not_real_user_uplift=receipt.get(
                "synthetic_sessions_are_not_real_user_uplift", True
            ),
            evidence=receipt.get("evidence", {}),
        )
    )
    require(
        receipt.get("evidence_sha256") == expected_hash,
        "Retrieval decision receipt hash mismatch; start a fresh retrieval run.",
    )
    require(
        isinstance(configured, dict) and bool(configured),
        "Declare adopted_retrieval in config.local.json matching the retained retrieval receipt.",
    )
    norm_cfg = normalize_retrieval_settings(configured)
    norm_rec = normalize_retrieval_settings(receipt.get("settings"))
    if allow_field_transition:
        compare_keys = ("size", "depth", "cutoff", "weight", "k", "policy_filter")
        require(
            all(norm_cfg[k] == norm_rec[k] for k in compare_keys),
            "config.local.json adopted_retrieval non-field controls differ from retained M1-D3 retrieval decision receipt.",
        )
    else:
        require(
            norm_cfg == norm_rec,
            "config.local.json adopted_retrieval does not match retained retrieval decision receipt.",
        )
        if norm_cfg.get("field") == "tuned_vector":
            require(
                receipt.get("decision") == "ADOPT",
                "config.local.json selects tuned_vector, but retained retrieval receipt did not ADOPT tuned embeddings.",
            )
            require(
                isinstance(receipt.get("tuned_checkpoint_id"), str)
                and bool(receipt["tuned_checkpoint_id"].strip()),
                "Retained tuned retrieval receipt is missing tuned_checkpoint_id.",
            )
            if expected_checkpoint_id is not None:
                require(
                    receipt["tuned_checkpoint_id"] == expected_checkpoint_id,
                    "Retained tuned_checkpoint_id does not match selected m2-demo1 checkpoint.",
                )
    return {
        "status": "VERIFIED_RECEIPT",
        "retrieval_provenance": "VERIFIED_RETRIEVAL_RECEIPT",
        "receipt_path": str(path),
        "receipt": receipt,
    }


def validate_approved_foundry_identity(model, version):
    """Reject any Foundry model/version outside canonical or owner-approved substitution pairs."""
    contract = read(ROOT / "course-contract.json")
    approval = contract.get("model_substitution_approval", {})
    if not approval.get("require_deployment_identity_match"):
        return
    require(
        isinstance(model, str) and bool(model.strip()) and isinstance(version, str) and bool(version.strip()),
        "foundry_model and foundry_version must be explicitly configured.",
    )
    allowed = {
        (approval.get("canonical_outline_model"), approval.get("canonical_outline_model_version")),
        (approval.get("configured_deployment_model"), approval.get("frozen_model_version")),
    }
    require(
        (model, version) in allowed,
        f"Foundry model/version ({model} / {version}) is not approved in app/course-contract.json model_substitution_approval; allowed pairs: {sorted(allowed)}.",
    )


def git_commit_sha():
    import subprocess
    try:
        return subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=5,
        ).strip()
    except Exception:
        return "UNKNOWN"


def redact_secrets(text):
    import re
    s = str(text)
    patterns = [
        (r"(?i)(authorization\s*[:=]\s*bearer\s+)[^\s\x27\x22]+", r"\1[REDACTED]"),
        (r"(?i)(bearer\s+)[A-Za-z0-9._\-]{16,}", r"\1[REDACTED]"),
        (r"(?i)(api[-_]?key\s*[:=]\s*)[^\s\x27\x22,;]+", r"\1[REDACTED]"),
        (r"(?i)(AZURE_(?:CLIENT_SECRET|SEARCH_KEY|OPENAI_API_KEY)\s*[:=]\s*)[^\s\x27\x22,;]+", r"\1[REDACTED]"),
        (r"(?i)(AccountKey=|SharedAccessSignature=)[^;\s\x22\x27]+", r"\1[REDACTED]"),
        (r"(?i)([?&](?:sig|sv|code|token)=)[^&\s\x22\x27]+", r"\1[REDACTED]"),
        (r"\b(?:github_pat|ghp|gho|ghu|ghs)_[A-Za-z0-9_]{12,}\b", "[REDACTED_TOKEN]"),
    ]
    for pat, repl in patterns:
        s = re.sub(pat, repl, s)
    return s


def command_log_path(demo, run_id="session"):
    safe_demo = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in str(demo))
    safe_run = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in str(run_id))
    return ROOT / "runs" / "logs" / f"{safe_demo}-{safe_run}.log"


def append_command_log(demo, run_id, command_str, output_text, exit_code, *, failure_hint=None):
    path = command_log_path(demo, run_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    entry = [
        "========================================================================",
        f"timestamp: {now()}",
        f"demo: {demo}",
        f"run_id: {run_id}",
        f"git_commit_sha: {git_commit_sha()}",
        f"command: {redact_secrets(command_str)}",
        f"exit_status: {exit_code}",
        "--- output ---",
        redact_secrets(output_text).rstrip(),
    ]
    if exit_code != 0 and failure_hint:
        entry += ["--- corrective_action ---", redact_secrets(failure_hint)]
    entry.append("")
    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n".join(entry) + "\n")
    return path
