# Auto-Dispatch Plan v1 — Planning Department Flow Automation

- Date: 2026-12-05 (America/Vancouver)
- Status: Approved by the user for a pilot run on 2026-12-05. Backup of the pre-reform flow was filed and read-back verified before this plan was written (ai-team commit `d46d34b00abce17cdb1be5792b750b13742dd165`, directory `team-process/backup-2026-12-05-pre-auto-dispatch/`, 23 files, byte-identical on read-back).
- Rule 0 (applies to this document and to every task sheet the dispatcher issues): all drafting, inter-AI communication, files and reports are in English; all measurement units use the SI convention (length in metres and kilometres, mass in kilograms, currency amounts written as plain text with the currency name, no bare currency symbols).

## 1. Purpose

Today every hand-off in the project review flow is carried by Muse: one post finishes, files its output to the repository, and Muse then opens the next post's window and issues the next order. The gaps between posts are idle time. This plan replaces the carrying with a standing dispatcher program: when a post's output lands in the repository and the flow state advances, the dispatcher automatically issues the next post's standard task sheet. Muse keeps only supervision, exception handling, dispute rulings, and reporting to the user.

## 2. Design

### 2.1 Trigger

- A post completes its step by filing its output to the repository (ai-team for non-sensitive material, stock-sim for stock material) through the existing channels (PAT auto-push or the write gateway).
- The filing changes the repository HEAD and advances the flow state machine. That state advance is the dispatch trigger. No state advance, no dispatch.

### 2.2 Dispatch

- The dispatcher holds a route table: for each flow step, the current post, the next post, and the standing conversation for the next post (per `conversation-registry.md`).
- On trigger, the dispatcher generates a standard task sheet from the fixed template (Section 3), opens the next post's standing window, and posts the task sheet.
- The task sheet carries links and instructions only. Full texts are never copied into windows: the receiving post reads the source files itself through the direct-read channels (repository raw links, Drive links, or the Doubao GitHub plugin folder).

### 2.3 Acceptance before advancing

- A step counts as complete only when the deterministic checks pass:
  1. Filing verification: the output file is in the repository and its SHA-256 matches the filer's receipt.
  2. Plan-number audit (for plan documents): `plan-number-audit.py` verdict is PASS, or FAIL items are dispositioned; REFERENCED items are listed, never silently passed.
  3. Work-log check: the responsible AI's work-log book carries the entry for this job (date and time in America/Vancouver, job name, conclusion with key numbers, source, material pointer).
  4. Evaluation-original check (for evaluation, re-evaluation and final-review results): `eval-original-check.py` item count matches between the original and any brief.
- Only after all applicable checks pass does the state machine advance and the next dispatch fire.

### 2.4 Exceptions and user-reserved decisions

- Any check failure, login expiry, CAPTCHA, quota exhaustion, missing output, or timeout stops the chain at that step and wakes Muse. The dispatcher never retries a blocked step on its own beyond one repeat attempt, and never papers over a failure.
- Three decision classes always stop and wait for the user, exactly as under the current flow: (1) spending money, (2) touching a bottom line or red line (per the red-line parameter whitelist), (3) changing direction. The dispatcher has no authority in these classes.

## 3. Standard task sheet template

Line 1 (mandatory, missing = no dispatch): Rule 0 statement (English drafting, SI units) plus the pre-dispatch gate: does this job need a continuously awake attendant (yes/no); does its reading plus writing exceed roughly 3,000 characters (yes/no); who assembles the dispatch package; who keeps the usage account.

Then, in order:

1. Task name and flow step.
2. Source pointers: repository paths and commit identifiers of the inputs; the receiving post reads them itself.
3. Instruction: what to do or what to check, in plain terms.
4. Output requirements: output file name and repository path; work-log entry (mandatory field in the receipt); usage entry for the task account.
5. Acceptance checks that will be run on the output (from Section 2.3).
6. Red-line reminder where the step touches one: stop and escalate instead of proceeding.

## 4. Post table (as staffed on 2026-12-05, after the user's change order)

| # | Post | Holder |
|---|---|---|
| 1 | Project Manager (skeleton and Patch decision instructions only) | Gemini |
| 2 | Project Manager Assistant (merge: full-text merge, reconciliation lists, format polish, strictly per Patch instructions) | Doubao (free web version) |
| 3 | Worker (filing, script checks, git diff) | WorkBuddy |
| 4 | Adversarial Review (also carries the first-review duty: full-text read and data verification every round; 3-round hard cap) | DeepSeek |
| 5 | Third-party Evaluation (non-standing, called only for major items) | Grok 2 (Expert mode) |
| 6 | Referee (technical and parameter disputes only) | Grok 2 (Expert mode) |
| 7 | Sandbox Trial Run (cold-start dry run before final review) | Doubao |
| 8 | Final Review (double-score method: executability score and purpose score first, then verdict and total score) | Grok 2 (Expert mode) |
| 9 | Secretary (briefs, query relay, memory candidates) | DeepSeek |
| 10 | Chief dispatcher and supervision | Muse |

Staffing change recorded: by the user's order on 2026-12-05, the Project Manager Assistant (merge) post moved from DeepSeek to Doubao (free web version). DeepSeek leaves that post only; its Adversarial Review and Secretary posts are unchanged. Doubao now holds two posts (merge assistant and sandbox trial run). The backup in Section 0 captures the flow as staffed before this change order.

## 5. Existing parts (inventory with status)

| Part | Status on 2026-12-05 |
|---|---|
| Flow state machine (Tencent Cloud server) | Built and tested: five steps advance in order, skip-step attempts rejected. Minimal implementation. |
| Write gateway (Tencent Cloud intake plus committer on the Muse VM, systemd) | Built and verified end to end; SHA-256 receipts on write and delete orders; server-side desensitization scan rejects credential-shaped content. |
| repo-head-audit-watch hook (Muse VM) | Live. Polls ai-team and stock-sim HEAD every 60 s at zero token cost; silent when unchanged; wakes an agent only on change; carries the seven audit duties migrated from the retired blind crons. |
| Direct-read channels | Verified live on 2026-12-05: Gemini reads via Drive links; Kimi and Qwen read via repository raw links; DeepSeek and WorkBuddy read via repository raw links; Doubao reads via its dedicated GitHub plugin folder. |
| plan-number-audit.py, plan-audit-gate.py, plan-audit-registry.json | Built; baseline manifest version 3 (24 frozen items, 11 calculation chains); REFERENCED third state implemented; gate level is registration plus patrol, not hard interception. |
| inbound-gate.py plus resident daemon (Muse VM) | Built; post-load health check passed on all six items on 2026-12-05. Its own off-site Healthchecks leg is not yet built (known gap, accepted). |
| eval-original-check.py | Built; self-tests passed; registration and reconciliation level, not physical interception. |
| Per-AI work-log books plus gatekeeper hourly reconciliation (Tencent Cloud server) | Live; manual verification run clean; one-week log-only observation runs to 2026-12-12. |
| PAT auto-push channel (ai-team, Contents read and write) | Live and verified, including single-commit multi-file pushes through the Git Data API. |
| secretary-brief-check.py | In place; every secretary brief must pass it before delivery. |
| Committer recovery script (vm-recovery.sh) plus dedicated Healthchecks check | Built and live-tested, including email-verified down and up alerts. |

## 6. Parts to build

1. Dispatcher core (pilot v0, installed with this plan): watches for the trigger (repository HEAD change plus state advance), generates the next post's standard task sheet from the Section 3 template, enqueues it, and writes a notification record to disk.
2. Send half: one window driver per post platform, able to open the standing conversation and post a task sheet (Gemini web, DeepSeek web, Doubao web, WorkBuddy web, Grok through the user's PC Chrome). Not built in v0; v0 enqueues only.
3. Acceptance wiring: the dispatcher runs the Section 2.3 checks itself and only then advances the state; in v0 the checks on the pilot are limited to filing verification by SHA-256.
4. Dispatcher heartbeat and its own off-site Healthchecks check, following the committer pattern.
5. State machine integration: consume the Tencent Cloud state machine's transitions directly instead of the v0 proxy trigger (repository HEAD change on a watched path).

## 7. Known limitations

- Web login expiry and CAPTCHA: daily keep-alive reduces the frequency but cannot eliminate it. A post whose login has died stalls its step and wakes Muse; the user may need to complete a verification.
- Grok 2 is reachable only through the Chrome browser on the user's own PC. When that PC is off, every Grok 2 step waits.
- DeepSeek web has no file export function. Long merged texts currently come back through conversation-page PDF extraction, which damages layout; the send half does not fix this.
- Doubao web reads no external links; its inputs go through its GitHub plugin folder or by upload into the conversation.
- Free-tier quota windows (for example 5 h windows) can exhaust mid-chain. The dispatcher must treat quota exhaustion as a wait state with a wake-up for Muse, not as a failure verdict on the work.

## 8. Rollback

- Stop the dispatcher (service or process) and remove its trigger. The flow reverts at once to the current mode: Muse issues every order manually. No flow document changes are required to roll back.
- Document restore point: ai-team commit `d46d34b00abce17cdb1be5792b750b13742dd165` (backup directory above, manifest with byte counts and SHA-256 values).
- The dispatcher never writes to flow documents; its outputs are task sheets in its queue and notification records, so rollback leaves no residue in the flow itself.

## 9. Pilot scope (v0)

- In scope for v0: the trigger half only — a harmless pilot filing on a watched path produces a generated task sheet in the queue plus a notification record, end to end, with timestamps.
- Out of scope for v0 (next step, not claimed as done): automatic posting into any standing window (the send half), acceptance wiring beyond SHA-256 filing verification, and direct state machine integration.
