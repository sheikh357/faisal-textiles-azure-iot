# Reproduction and closeout

## Deployment sequence
1. Create a resource group, Free F1 IoT Hub and two symmetric-key devices.
2. Create Standard LRS storage with `raw` and `alerts`; use `{date}/{time}` for the raw output and the container root for alerts.
3. Create Cosmos DB for NoSQL (free-tier discount if eligible), provisioned throughput, database `factory`, container `machine-avg`, partition key `/deviceId`, manual 400 RU/s.
4. Create StandardV2 Stream Analytics with 1 SU V2. Set IoT Hub JSON input alias `iot-younas-faisal`, consumer group `$Default`, outputs `raw`, `alerts`, `machine-avg`, and use the checked-in SQL.
5. Follow the workflow guide for the Logic App. Start Stream Analytics before running two separate device simulators. Use the actual BME280 code or the sanitized standalone example; never commit device strings.
6. Send ten readings per device, using a 30-second interval and three deliberate 35.5 C readings for loom-02. Wait for windows and blob writes to settle. Export Cosmos queries and inspect alert rows.
7. Check the optional Azure Monitor quota warning (threshold 6,400 out of 8,000 on the lab's F1 hub; not a machine overheat alert).

## Closeout
Stop both simulators and the Stream Analytics job, disable the Logic App, export evidence and review the assignment submission. Stop/disable states were verified in the original lab. The author subsequently confirmed deletion of the OAuth client and removal of Gmail access; Azure resource group deletion remains unverified. Confirm the correct subscription and resource group and preserve any data you want to retain before manually deleting the resource group. Deletion is irreversible. Rotate/revoke exposed OAuth credentials and any exposed device credentials. Check Cost Management for remaining costs; no exact billed total is claimed.
