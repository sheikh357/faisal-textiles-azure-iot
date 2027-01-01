# Faisal Textiles — Azure Industrial IoT Machine Health Monitoring

A hands-on manufacturing IoT lab for a fictional textile factory. Built, tested and documented during the Pakistan Software Export Board (PSEB) Cloud Infrastructure training programme at PNY Trainings.

**Author:** Muhammad Younas Sohail · **Completed:** 1 January 2027 · **Status:** Tested and submitted; Stream Analytics stopped, Logic App disabled, and Gmail authorization revoked. Resource-group deletion is not yet verified.

[LinkedIn project showcase](https://www.linkedin.com/feed/update/urn:li:activity:7544805793175617537/) · [Author's GitHub portfolio](https://github.com/sheikh357#featured-work)

## Results at a glance

| Experiment | Observed result |
|---|---|
| Device ingestion | **20 readings**, ten from each of two independently authenticated simulated looms |
| Streaming analytics | **15 one-minute Cosmos DB aggregation documents**, 20 total readings |
| Overheat detection | **6 readings > 30°C**, across **5 affected windows** |
| Controlled heat test | Three injected 35.5°C readings on loom-02; **35.5°C** overall peak |
| Notification | Stream-generated alert blobs triggered Gmail warnings; separate manual test succeeded |
| Quota monitoring | Azure Monitor Severity 2 rule, 6,400 of 8,000 daily messages |

> **Key engineering finding:** An overheating event is not the same thing as a notification. An append-mode Blob Storage output groups events into files; a blob-add/modify trigger can send multiple emails for the same file. Event-level identification and deduplication would be essential in a production alerting pipeline.

## Architecture

![As-built architecture: two simulated looms, IoT Hub, Stream Analytics, raw and alert blob outputs, Cosmos DB, Logic Apps, Gmail, and Azure Monitor](architecture/architecture.png)

[Download the architecture PDF](architecture/as-built-diagram.pdf)

- **UAE North:** IoT Hub ingestion, Blob Storage archives, Logic App notification workflow.
- **Sweden Central:** Stream Analytics and Cosmos DB; regional availability informed service placement.
- Three SQL outputs implemented: archive every event, filter temperatures above 30°C, aggregate averages and maxima per device in fixed one-minute windows.
- A system-assigned Logic App managed identity has the Storage Blob Data Reader role scoped to the alerts container. Gmail used its own OAuth connection; it is no longer authorized.
- The separate Azure Monitor action group handled IoT Hub message-quota warnings, not temperature alerts.

| Setting | Lab configuration |
|---|---|
| IoT Hub | F1 (free), one unit, 8,000 messages/day |
| Device identities | `loom-01` and `loom-02`, symmetric keys |
| Simulator | Raspberry Pi/BME280 simulation, 30-second configured interval |
| Stream Analytics | StandardV2, 1 SU V2; JSON input, `$Default` consumer group |
| Raw output | Standard LRS Blob Storage, dated path pattern |
| Alert output | Root-level append blobs; strict `temperature > 30` |
| Cosmos DB | NoSQL, `factory/machine-avg`, `/deviceId`, 400 RU/s manual |
| Aggregation | `AVG(temperature)`, `MAX(temperature)`, `COUNT(*)`, one-minute tumbling window |

## Validation

![Temperature chart derived from the 20 completed simulated readings, with threshold and controlled injections marked](evidence/temperature-readings.png)

| Metric | loom-01 | loom-02 | Total |
|---|---:|---:|---:|
| Telemetry readings | 10 | 10 | 20 |
| Aggregation documents | 7 | 8 | 15 |
| Readings above 30°C | 2 | 4 | 6 |
| Windows with max above 30°C | 2 | 3 | 5 |
| Peak temperature | 31.32°C | 35.50°C | 35.50°C |

### Cosmos DB validation

![Cropped Azure Data Explorer query results, showing 10 readings per device](evidence/cosmos-device-summary.png)

The two original Cosmos DB result exports and simulator transcript agree on device reading counts and peak temperatures. The six rows in the filtered alert transcript exactly match the six above-threshold simulator readings.

### Gmail notification

![Cropped Gmail inbox showing stream-generated overheating alert subjects](evidence/gmail-alert-inbox.png)

The workflow first succeeded on a separately uploaded test blob. The final run generated two root-level append blobs and five visible warning emails in the supplied inbox crop, including repeated blob names. This verifies notification delivery, not exactly-once or per-reading delivery. The independent manual test and earlier `machine-01` trial are excluded from the 20-reading result.

Run the offline evidence checks with Python 3 (standard library only):

```bash
python tests/validate_evidence.py
```

This checks the provided exports and transcribed measurements, not a new Azure execution or byte-for-byte validation of the original downloaded raw files.

## Repository guide

| Path | Contents |
|---|---|
| [architecture/](architecture/) | As-built PNG and PDF; alternate editable Graphviz schematic |
| [docs/reproduction.md](docs/reproduction.md) | Configuration, test sequence, cleanup and limitations |
| [queries/stream-analytics.sql](queries/stream-analytics.sql) | Actual deployed SQL: raw, alerts, and per-minute machine statistics |
| [queries/cosmos-validation.sql](queries/cosmos-validation.sql) | Cosmos DB query examples for test validation |
| [simulator/](simulator/) | Sanitized synthetic device example (not original BME280 export) |
| [workflow/](workflow/) | Managed identity, Blob trigger and Gmail configuration guide |
| [evidence/](evidence/) | Original query exports, transcribed measurements, derived chart and privacy-reviewed screenshot crops |
| [tests/validate_evidence.py](tests/validate_evidence.py) | Reproducible offline data checks |

## Limitations and next steps

This is a simulated educational deployment, not a production manufacturing system or an ML-based predictive-maintenance model. The sample is intentionally small; it does not establish reliability, real-world downtime reduction, or measured event-to-email latency. The diagram and repository describe the tested deployment, not a fully automated infrastructure-as-code solution. Azure charges were not independently verified. The dedicated resource group is pending deletion confirmation; the streaming job was stopped and Logic App disabled. OAuth credentials were revoked after submission.

For production: use certificate-based device provisioning, deterministic event IDs and deduplicated alerting, durable operational dashboards, network restrictions, and a fully parameterized Bicep or Terraform deployment. Machine-failure prediction would require suitable labeled history and its own evaluation.

## Acknowledgments

Completed during [Pakistan Software Export Board (PSEB)](https://www.linkedin.com/company/pseb/) Cloud Infrastructure training at [PNY Trainings](https://www.linkedin.com/company/pny-trainings/), with guidance from [Muhammad Arslan Akmal](https://www.linkedin.com/in/arslanakmal/).

[Author on LinkedIn](https://www.linkedin.com/in/muhammad-younas-sohail-b5a753225/) · [ShopBazaar](https://github.com/sheikh357/shopbazaar-azure-autoscaling) · [NovaBank](https://github.com/sheikh357/novabank-azure-hub-spoke)

Private LMS details, personal email addresses, subscription IDs, connection strings, OAuth secrets and the private submission archive are intentionally excluded.
