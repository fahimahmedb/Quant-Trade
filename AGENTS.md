# AGENTS.md — Quant-Trade code/canonical agent entrypoint

This branch is the executable product authority. It is NOT the project/governance authority.

## Mandatory bootstrap

Before substantive work, fetch/reconcile both canonical branches and read, in this order:

1. `project/canonical:QUANT_NORTH_STAR.md`
2. `project/canonical:governance/AI_WORKING_METHOD_V1.md`
3. `project/canonical:governance/CURRENT_PROJECT_STATE.md`
4. the exact current `code/canonical` SHA and only the evidence needed for the current decision.

Machine-readable method contract:
`project/canonical:governance/AI_WORKING_METHOD_V1.json`.

For every material AI mission, before substantive mutation:

- create or replace `.quant/MISSION_ADMISSION.json` from fresh canonical state;
- bind the exact fresh `project/canonical` SHA, admitted `code/canonical` base SHA, current router blob identity, mission identity, blocker/decision, F0–F6 gate or recorded blocker, capability disposition, decisive test, counterexample, minimal `primary_evidence` for decision-changing exact claims, durable output, next action, Owner-authority status and active-seam/concurrency count;
- validate that real receipt with `scripts/validate_ai_working_method.py --admission ...` against the fresh identities;
- if either canonical head or router identity moves before publication, reconcile and regenerate the admission instead of reusing it;
- include a matching `Mission-ID: <mission_id>` commit trailer for a material code change.
- before push, inspect the candidate commit trailer and both remote heads; qualify a material code push against the admitted project SHA before publishing a project-side follow-up. If the project SHA moves, renew the receipt against fresh heads; never weaken the gate or retroactively label the failed SHA PASS.

A copied/stale receipt is not admission. Material code/workflow changes that do not update the receipt are non-authoritative and the canonical method workflow must reject them. Pure `data/feeds/**` ingestion updates are exempt because they are not AI project missions.

Do not route current work through old Blue handoffs, the repository default branch, historical `NEXT_BUILD_MISSION.md`, stale issues/prompts, or chat memory. Those may be evidence only.

## Authority split

- `project/canonical` owns objective, current router, decisions, scientific memory, receipts, blockers and next action.
- `code/canonical` owns executable code, tests, workflows and deployment/runtime helpers.

No third branch may become current authority. After final migration, extra branch creation is a policy failure unless Owner authority explicitly changes the contract.

## Work rule

Follow:

`REUSE > CONNECT > REPAIR > BUILD`

For a material mission, prove:

- exact current subject;
- current blocker/decision;
- how the work can change that decision or close/protect an F0–F6 finish gate;
- existing capability disposition;
- minimal decisive test;
- one concrete counterexample;
- durable output required;
- next action after PASS/FAIL/BLOCK;
- whether Owner authorization is required.

If the mission cannot change a current decision, close a finish gate, prevent a demonstrated regression or collect required evidence, return `PARK` or `NO_CHANGE_REQUIRED`.

## Concurrency

- one mutating Builder per capability/seam;
- at most two active decision-changing lanes total;
- independent Reviewer is read-only on the exact published subject;
- if `code/canonical` moves, reconcile before publishing; never overwrite newer canonical work;
- a blocked lane is PARK/BLOCK, not permission to build substitute architecture.

## Large admitted missions: continuation and external-resource discipline

For an admitted BUILD/REPAIR scope, resolve ordinary reproducible defects in the **same** work unit: reproduce, make the smallest in-scope fix, execute real tests, challenge one material counterexample, and continue while budget and authority remain. An analysis-only or read-only mandate remains read-only. Do not return to the Owner for routine delegated technical choices.

Before any Codex/secondary agent, paid dispatch, automatic triggering comment or retry, require explicit Owner authorization **for that dispatch**, verified remaining quota/budget, actual source/permission access in the intended agent environment and no concurrent mutator. A generic build mandate, prior successful access or a connector acknowledgement does not suffice. Unknown quota/access => BLOCK dispatch locally, continue independent permitted work. Do not silently dispatch another agent.

CHECKPOINT records state and permits continuation; it is not FINAL_HANDOFF or proof of automatic next-session wake. Revalidate canonical heads/admission and publish exact test evidence as required, but do not turn a technical re-fence into an unnecessary Owner approval. Distinguish in-session repair, fresh-agent recovery and truly automatic re-dispatch; none implies the others.

These rules supplement—not replace—the canonical project method. Machine admission checks cover **declared** agent-dispatch intent; they do not prove all real agents obey them. Report actual work qualified per authorized resource, not just zero Owner contacts.

## Bounded opportunity-rescue decision

Read `project/canonical:governance/AI_WORKING_METHOD_V1.md` §5.1
(`SOLUTION_SEARCH_BEFORE_PARK`). Before an implementation-wide
`PARK/BLOCK`, distinguish route-specific obstacles from mechanism
falsification and examine lawful, pre-outcome documentary alternatives
within existing authority/budget. Preserve frozen protocols, scientific
memory, multiplicity and proof levels. A terminal material completion
must carry the disposition scope, decision-changing review and exact
reopen condition; no new task/trading right is implied. Do not delay
a genuine authority or safety stop.

## Evidence law

Built, tested, qualified, integrated, promoted, active, used and end-to-end proven are different states.

- local-only work is never PASS;
- CI/review for SHA A does not qualify SHA B;
- reviewer without exact candidate/evidence returns BLOCK_EVIDENCE/UNKNOWN;
- publish exact remotely recoverable bytes/state before handoff or completion claim;
- preserve one bounded next action after every material interruption.

For every decision-changing exact claim naming a SHA, commit title, path, blob, run, receipt, current head or runtime event:

- open the decisive primary object in the current mission;
- record the minimal provenance in `.quant/MISSION_ADMISSION.json:primary_evidence`;
- Owner statements, summaries, comments, search results and chat memory may locate an object but do not prove the exact claim;
- if the opened primary object contradicts the candidate claim, the primary object wins and the candidate claim is `CONTRADICTED`;
- if no identifiable primary source exists, use `UNKNOWN_SOURCE`; never fill the gap by inference;
- historical/stale evidence cannot prove a current-head/current-runtime claim without fresh equivalence;
- never state an exact SHA/title/path/blob/run as verified unless the decisive primary object was actually opened.

A material PASS/handoff must be bound to the validated admission identity. The AI Working Method Gate performs post-push exact-SHA validation; that is detection/qualification, not server-side prevention unless GitHub required-check enforcement is separately proven.

## Scientific / operational boundaries

Never simplify away exact identity, causal/PIT provenance, frozen scientific exposure, negative memory, fail-closed authority, or the distinction between hosted CI and actual deployment/use/E2E proof.

A code PASS grants no economic experiment, prospective observation, production deployment, real-capital or live-trading authority.

## Finish line

The bounded engineering/autonomy finish contract is F0–F6 in `governance/AI_WORKING_METHOD_V1.md` on `project/canonical`.

Every proposed material task must identify which finish gate or current blocker it changes. Do not expand architecture merely to create activity.


## Role and skill routing (responsibilities, not new authority)

A role is a bounded responsibility, not a permanently running agent. Reuse the
existing Builder, Reviewer, Research, Operator and coordinator roles. Apply the
same project method and admission gate; no role or skill grants permissions.

| Responsibility | Scope and output | Skill (load only when useful) |
|---|---|---|
| Coordinator | Resolve current priority, duplicate work and handoffs; no independent scientific PASS. | quant-orient, quant-handoff |
| Research principal | Own one economic question and its scoped disposition; recover prior evidence before proposing a new experiment. | quant-research-recovery |
| Research assistant / data sourcing | Delegated Research function: identify exact source, rights, clocks and coverage; no outcome access or scientific validation without separate authority. | quant-research-recovery |
| Builder | Repair or connect the exact admitted seam, test and publish. No new architecture without a demonstrated gap. | quant-orient, quant-handoff |
| Independent Reviewer | Read-only challenge of the exact published subject; scoped evidence-based verdict, not repeated global audit. | quant-audit, quant-proof |
| Operator | Existing runbook and authorized runtime actions only; report actual host evidence, not CI as deployment. | quant-proof, quant-handoff |

Claude uses `.claude/skills/<name>/SKILL.md`; Codex discovers the same files via
`.agents/skills/<name>` relative symlinks. Each skill retains explicit invocation
(policy allow_implicit_invocation: false for Codex). For any host without
native discovery, read the selected canonical SKILL.md directly. No copies. These are reusable instructions, not
a second router, role registry, or permission layer. Do not load all skills.
Do not start a subagent or paid dispatch merely because a role is listed.

For recovering research, preserve original result and trial identity, separate
a rejected expression from a blocked source and a positive exploratory signal,
and attach one exact reopen condition and next action. Reuse the existing
scientific ledgers and the closed historical audit; no second experiment ledger.
The 2026-12-12 Git history closure is historical evidence, not authority to
reopen frozen outcomes. A completed lot is not a completed admitted mission.

## Reporting

A completion report must state:

- exact branch + SHA;
- what changed;
- tests actually executed and results;
- admission identity for any material mutation;
- claim ceiling;
- durable project-state update if decision-changing;
- blockers/unknowns;
- next bounded action.

Final rule:

`CLOSE THE NEXT REAL GATE. REUSE BEFORE BUILD. PUBLISH BEFORE HANDOFF. TEST THE EXACT SUBJECT. PRESERVE THE NEXT ACTION.`
