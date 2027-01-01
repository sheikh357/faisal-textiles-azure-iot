# Overheating notification workflow

This describes the deployed Consumption workflow; the exported full workflow JSON is on the author's PC and is not included as an exact export.

1. Create a system-assigned identity for the Logic App.
2. Assign Storage Blob Data Reader at the alerts container scope.
3. Configure the Azure Blob Storage managed connector with managed identity: **When a blob is added or modified (properties only) (V2)**, account name, container `alerts`, polling every minute.
4. Configure Gmail **Send email (V2)** using Bring your own application and your own OAuth client and consent. Register the exact redirect URI shown during authorization. The lab used `https://global.consent.azure-apim.net/redirect/gmail`.
5. Use the maintenance email address as the recipient. Subject: `WARNING: Faisal Textiles - Machine Overheating - @{triggerBody()?['Name']}`. Body includes threshold, severity, storage container and alert file name.
6. Ensure alerts are written to the container root to match the polling trigger in this implementation. Append updates can generate repeated messages for a blob. An email per telemetry event is not guaranteed.
7. Test with a separate synthetic alert blob, then repeat using actual simulated telemetry via the streaming job.
8. Stop the job and disable the Logic App after the test. Revoke exposed OAuth credentials or rotate and reconnect if retaining the workflow.

No real secret, key, recipient email, subscription identifier or OAuth client identifier is stored in this repository.
