---
name: aipm-prd
description: Write or revise an AI product requirements document. Use for first releases, post-launch feedback, UX changes, bug fixes, acceptance criteria and traceable Markdown revision history (产品需求文档、PRD 迭代、缺陷修复、版本追溯).
---

# Keep each product decision in the PRD

Work in the requester's language. A decision discussion can end with proposed behavior and acceptance checks. When drafting or revising a PRD, retain each complete Markdown snapshot so a reader can start with the latest one.

## Read the baseline first

1. Find the latest full PRD for this feature. Verify its document number, corresponding product release, rollout status and supporting incident or feedback. If only excerpts exist, propose changes and identify missing sections. Avoid reconstructing released history from memory.
2. Explain the change through a user task. Record the previous behavior, first point of friction, consequence and proposed behavior. Distinguish proposals, review, deployment and verified results. Mark untested claims as pending and invented examples as fictional.
3. Follow the project's numbering convention. A reasonable default is 1.0 for the baseline, 1.1 and 1.2 for refinements and 2.0 for a changed core workflow. Product patch 2.2.2 might correspond to PRD 2.3 after 2.2. Use three document components when a patch deserves its own revision. Compare numerically so 1.10 follows 1.9.
4. Keep one directory per feature. Start from the complete previous body. Retain unchanged constraints and case IDs. Identify retired and replaced requirements. Write a new `PRD-vNUMBER.md` file. Preserve status changes as new entries. For rollbacks, record the restored behavior, source version and reason in a new snapshot.

## Make the latest snapshot self-contained

**Open with the decision and changes.** Include the prior link, current document number, corresponding product release, date, owner when known, and status. Explain prior and new behavior, trigger, scope, evidence and regression cases. State the initial purpose for the first release.

**Keep the full current requirements in the middle.** Cover audience, task, exclusions, fallback workflow, constraints, measures, rollout and rollback. Specify what the model can suggest, what the app can do automatically and what requires a person's choice. Name who can cancel, undo or recover. Define observable acceptance checks and distinguish targets from measured results.

| Situation | Baseline or failure | Requirement | Acceptance check |
| --- | --- | --- | --- |
| Ordinary use | Confirm an edit to replace the selection | Keep the flow | Accept and undo, then compare with the original |
| Bug fix | Editing after preview leaves an old suggestion applicable | Check revision and selection at commit | Replay a fixed suggestion with edits before arrival and after preview. Neither path may overwrite silently |
| Recovery | A conflict leaves the writer unsure how to continue | Preserve the latest text and offer dismissal or retry | Dismiss and compare the draft, then retry and inspect the request text |

**Finish with a cumulative revision table.** Show the total count, newest first. Include document links, product version, date, status at the time, changes since the preceding version, reason, evidence and verification outcome. Log later status changes separately. Retain the history of retired behavior.

## Try the workflow

Open the [Fictionwick 2.0 example in Chinese](examples/fictionwick/PRD-v2.0.md) and follow its history links. This fictional sequence covers confirmation in 1.0, stale-result labeling in 1.1, a post-preview overwrite fix in 1.2 and side-by-side candidates in 2.0. Document 1.2 tracks product patch 1.1.1.

Run the [snapshot helper](scripts/prd.py) from this skill directory with Python 3.10 or newer. Begin in a fresh directory. The initial body file starts with a Markdown H1 and contains the complete requirements. The script supplies the revision summary and history.

For a quick rehearsal, save this fictional example in a fresh `draft.md` file.

```md
# Fictionwick · Review an edit

A writer may keep writing while a suggestion is generated.
If the original passage changed, keep the newest text and show the suggestion separately.
The writer may select Dismiss.

F1 · Edit during generation. Dismiss the suggestion and verify the manual edit survives.
```

```sh
python3 scripts/prd.py --dir docs/rewrite --body draft.md --lang en --version 1.0 --product 1.0.0 --status Draft --what 'Preview edits' --why 'Protect manual changes' --evidence 'F1 pending'
python3 scripts/prd.py --dir docs/rewrite --from 1.0 --version 1.1 --product 1.0.1 --status Review --what 'Retry after conflict' --why 'Avoid retyping' --evidence 'F2 pending' --replace 'select Dismiss.' 'select Dismiss or retry on the latest draft.' --dry-run
```

The second command previews a diff. Match one literal in the previous body. Repeat `--replace` for more edits. Review and omit `--dry-run` to create the new file. Omit replacements for status-only changes. The date defaults to local today unless supplied with `--date YYYY-MM-DD`. History fields must be single lines without pipes.

Use one writer at a time. The helper rejects stale baselines, repeated or decreasing versions, ambiguous edits and inconsistent histories. It checks structure and history only. Compare full snapshots under version control to check that existing requirements survived and verify results against the acceptance cases. Keep legacy originals when migrating other formats in a separate directory.

```sh
python3 scripts/prd.py --dir examples/fictionwick --check
python3 scripts/test_prd.py
```
