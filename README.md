# Digital lending system transformation

**Sreenath Suman | Independent design study.** Harbourline is fictional. All volumes, timings, defects and targets are illustrative. No employer material, real applicants, interviews or lending approvals.

## Power BI dashboard

[![Power BI: application volumes, losses and conversion at each lending stage for assisted, desktop and mobile applicants](funnel/screenshots/Lending_Funnel.png)](funnel/screenshots/Lending_Funnel.png?raw=true)

## Start here

**New analysis:** [Application conversion funnel](funnel/README.md). Compare document submission by channel and audit queue timeouts. Open `funnel/Dashboard.html` locally. Later credit decisions and funding are simulated separately from the prototype.

Read the [12 page case study](Lending-Case.pdf) or extract the project and open **Prototype.html** in your browser. Simulate a queue timeout and check that a retry does not create another task.

[Download the complete project (ZIP)](https://github.com/Sree0-0-9/digital-lending-system-transformation/archive/refs/heads/main.zip)

Start with [the case file](Lending-Case.pdf), then open [the prototype](Prototype.html) offline. Press Send with no evidence. Record consent and identity, select Current PDF and simulate an outage. Clear the outage and retry. Send a second time. One Q1048 task should remain. Switch to read only and try to submit.

## Working papers

* [BRD](BRD.md) and [functional specification](FRS.md) define the business problem, state transitions, fields, exception handling and proposed service controls.
* [Current](Current.svg) and [future](Future.svg) process views have editable BPMN 2.0 sources: [current](Current.bpmn), [future](Future.bpmn). [View the UML sequence](Handoff.svg) or edit [the PlantUML source](Intake.puml).
* [Story backlog and acceptance criteria](Stories.csv) can be mapped to Jira Summary, Description, Issue Type, Priority and custom acceptance criteria. Map the reference fields as text, not Jira issue keys. [Wireframe](Review-screen.svg) is an SVG design source for Figma. Neither requires an online workspace to review.
* [Requirements traceability matrix](Traceability.csv), [UAT scripts](UAT.csv) and [sample defect register](Defects.csv). These are proposed business tests and hypothetical defect examples, not sign off. [Prototype checks](Prototype-checks.csv) report only automated browser checks.
* [Business case](Business-case.md) separates capacity value from cash savings. [Implementation plan](Implementation.md) includes pilot controls, exit criteria and rollback.

The demo is intentionally in memory. Persistent idempotency, backend authorisation, malicious file handling, storage, performance, alerting and privacy controls require an integrated environment. Do not submit personal data.
