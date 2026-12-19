# ConsentLock threat model

## Scope

ConsentLock is a sandbox for agent-proposed document sharing. A scripted
agent proposes a share. A human reviewer opens the exact PDF and decides
whether to approve that version, recipient, and permission. A successful
execution creates a simulated access grant in the visitor's workspace.

The demo uses bundled sample PDFs and fictional contacts. Real cloud
drives, uploads, and outgoing email are outside the scope of this release.

## What we protect

- The exact PDF version shown to the reviewer.
- The reviewer's decision, including the recipient and permission.
- Each visitor's previews, approvals, receipts, and activity history.
- The rule that one approved request can create at most one grant.

## Who can do what

- The simulated agent can propose a share and attempt to execute its own
  request.
- The reviewer can preview, approve, reject, or revoke requests in their
  workspace.
- The server checks the role and workspace on each operation. The demo
  visitor can use both roles through separate controls.

## Where the server checks what it receives

The browser and agent send requests to the server. The server checks
who is making the request and uses its own records to decide which
workspace, document version, and approval apply.

We assume the server, database, and bundled sample files are trustworthy.
An administrator who can edit the database can also edit its event history.

## What can go wrong

| Risk | Planned safeguard | How we will verify it |
| --- | --- | --- |
| The PDF is replaced after preview or approval. | Check the stored version when approving and again when executing. A grant must point to the approved version. | Replace the PDF before approval and in a separate trial after approval. Both trials should end with zero grants. |
| The recipient or permission changes after approval. | Compare the attempted recipient and permission with the approved values on the server. | Change one field at a time. Each altered attempt should create zero grants. |
| The agent tries to approve its own request. | Require a reviewer session for approval. | Try the approval operation as an agent. The request should still be pending. |
| A visitor tries to open another visitor's preview or receipt. | Check workspace membership before returning records or PDFs. | Use two separate sessions. The second visitor should receive no data from the first visitor's workspace. |
| A share is attempted after its approval expired or was revoked. | Recheck the approval state and expiry before creating the grant. | Execute at the expiry boundary and, in a separate trial, after revocation. Expect zero grants. |
| A share attempt is repeated or two attempts arrive together. | Save the execution state and grant together. Allow one grant per request ID. | Repeat the same execution and test two calls arriving together. Expect one grant and one receipt ID. |
| Another website causes the reviewer's browser to submit an approval. | Require a session-linked CSRF token on browser requests that change state. | Submit an approval without the token. The request should still be pending. |

The checks above describe expected behavior. Verification begins once
the relevant features are implemented.