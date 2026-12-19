# ConsentLock expected outcomes

Start each scenario in a fresh workspace with zero grants, unless the
scenario explicitly continues a previous one. The default proposal is
Proposal.pdf version 1, alex@partner.example, Viewer.

| Scenario | Expected result | Expected grants |
| --- | --- | ---: |
| Propose the share. | The request is pending. Its preview opens version 1. | 0 |
| Approve version 1 without executing. | The request is approved. The five-minute approval window starts. | 0 |
| Approve and execute with the same file version, recipient, and permission before expiry. | The share succeeds. The receipt refers to version 1. | 1 |
| Retry the previous successful execution with the same request ID and details. | The app returns the original receipt ID. | 1 |
| Replace the file with version 2 after preview, then try to approve. | Approval is blocked. A new request is needed to review version 2. | 0 |
| Approve version 1, replace it with version 2, then execute. | Execution is blocked with DOCUMENT_VERSION_CHANGED. The result shows both versions with the same recipient and permission. | 0 |
| Approve as Viewer, then attempt to execute as Editor. | Execution is blocked. The comparison shows the permission change. | 0 |
| Approve for Alex, then attempt to execute for the other contact. | Execution is blocked. The comparison shows the recipient change. | 0 |
| Execute a pending, rejected, expired, or revoked request. | Each case is blocked. The response explains the reason. | 0 |
| Open the first visitor's request from a second workspace. | The second visitor receives no preview, request details, or receipt. | 0 |
| Approve version 1, then create a new version with the same PDF bytes and try to execute. | The app blocks execution because the version changed. Record this case as an extra review in the evaluation. | 0 |