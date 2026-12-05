# Auto-Dispatcher v0 Pilot Test Record

- Date: 2026-12-05 (America/Vancouver)
- Plan: `team-process/auto-dispatch-plan-v1.md` (ai-team commit `fbd1735105fd47167f34c8b224afc25a72890fa7`)
- Precondition met before installation: backup of the pre-reform flow filed at ai-team commit `d46d34b00abce17cdb1be5792b750b13742dd165` and read-back verified (23 of 23 files byte-identical, sizes and SHA-256 compared).
- Staffing note: the generated pilot task sheet routes to the Project Manager Assistant (merge) post, held by Doubao (free web version) since the user's change order on 2026-12-05.

## What was installed

- Dispatcher: `/home/hatch/workspace/scripts/auto-dispatcher-v0.py` (trigger half only, per plan Section 9). Polls the ai-team HEAD every 10 s; on a new filing under the watched path `team-process/pilot-dispatch/`, it generates the next post's standard task sheet, enqueues it, and appends a notification record.
- State file: `/home/hatch/workspace/scripts/dispatcher-state.json`
- Queue directory: `/home/hatch/workspace/scripts/dispatch-queue/`
- Notification log: `/home/hatch/workspace/scripts/dispatch-notifications.jsonl`

## Measured run (all times America/Vancouver, UTC-7 as recorded by the host clock)

| Time | Event |
|---|---|
| 13:49:59 | Dispatcher started; baseline recorded at HEAD `fbd1735105fd47167f34c8b224afc25a72890fa7` (no dispatch for pre-existing state). |
| 13:50:03–13:50:08 | Harmless pilot filing pushed: `team-process/pilot-dispatch/pilot-001-source.md`, commit `31afa109f89aaf498b75fb93e9d85fc315485add`. |
| 13:50:11 | Dispatcher detected the filing, generated task sheet TS-0001, enqueued it, and wrote the notification record. Detection latency: about 3 s after the push completed, within one 10 s poll cycle. State advanced: filed → task-sheet-queued. |

## Products

- Task sheet: `/home/hatch/workspace/scripts/dispatch-queue/task-sheet-TS-0001.md` (1,547 bytes). Verified by reading: line 1 carries Rule 0 plus the pre-dispatch gate; the sheet names the task, the source path and commit, the instruction, the output and receipt requirements, the acceptance checks, and the red-line stop rule. It routes Project Manager → Project Manager Assistant (merge).
- Notification record: the `task_sheet_queued` line in `/home/hatch/workspace/scripts/dispatch-notifications.jsonl`, carrying the sheet identifier, both posts, the source path and commit, the task sheet path, and the state transition.

## Verdict

The trigger half works end to end on a real filing: repository filing → detection → standard task sheet generated → queued → notification record on disk.

## Not done (next steps, not claimed)

- Send half: no task sheet has been posted into any standing window; all window drivers are unbuilt.
- Acceptance wiring beyond the pilot's own read-back checks (the Section 2.3 checks are not yet run by the dispatcher itself).
- Direct integration with the Tencent Cloud flow state machine (v0 uses the repository HEAD change on a watched path as the proxy trigger).
- Dispatcher heartbeat and its own off-site Healthchecks check.
- The dispatcher was stopped after this test; it is not running as a standing service.
