# Functional requirements

Sreenath Suman | Independent simulation. No employer data or operational approvals.

## FR01  Permission check  /  BR03

Verify assignment and role on every submission before revealing missing items. Deny viewers and retain case state.

## FR02  Consent gate  /  BR01

Require a current consent indicator. If missing, record the gap and retain ownership with intake.

## FR03  Income evidence  /  BR01

Accept only a current verified PDF record. Distinguish absent, expired and unsupported items. Do not pass files in queue events.

## FR04  Identity gate  /  BR01

Require verified identity. Return all outstanding items together rather than showing only the first error.

## FR05  Acknowledged handoff  /  BR02

Pass case ID, evidence version and submission key. Assign to Credit operations only after a valid reference is committed. No credit decision is made.

## FR06  Duplicate control  /  BR02

Reserve a unique case and evidence version pair. On replay return the committed reference. Reconcile uncertain results against that key before retrying.

## FR07  Queue recovery  /  BR02

Set Pending handoff on timeout. Preserve the key and owner. Retry must recheck evidence and reuse the key.

## FR08  Event history  /  BR03

Record UTC time, case, actor ID, role, outcome and reference if known. Never log documents, account numbers or names.

## FR09  Response time  /  BR04

Proposed service target: p95 validation time at most 2 seconds at 25 concurrent users. Include validation failures, exclude file transfers.

## FR10  Aged exceptions  /  BR04

Flag cases pending 15 minutes or longer. Deduplicate alerts by case and version. Close on acknowledgement.

Field | Type | Rule
--- | --- | ---
case_id | Text, required | Source case reference. Never use a customer name.
evidence_version | Positive integer | Reconcile a pending version before resubmitting changed evidence.
assigned_role | Server context | Verify current user and assignment on every action.
consent / identity | Boolean | Only verified true passes. Null is invalid.
income_state | Enumeration | Missing, current PDF, expired or unsupported.
review_ref | Nullable text | Set on acknowledgement. Unique per task.
event_at | UTC timestamp | Use system time, not a value supplied by the client.

From | Trigger | To | Owner
--- | --- | --- | ---
Draft | Validation fails | Needs evidence | Intake
Needs evidence | Valid, queue accepts | In review | Credit operations
Draft or corrected | Queue timeout | Pending handoff | Intake
Pending handoff | Retry acknowledged | In review | Credit operations
In review | Repeat request | In review | Credit operations
Any state | Access denied | No change | No change
