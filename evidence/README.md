# Evidence provenance

- `cosmos-device-summary.json` and `cosmos-overheating-windows.json` are the two original exported query results supplied by the project author (January 1, 2027).
- `overheating-events-transcript.json` is a JSON array transcribed from the six actual rows printed in Git Bash after downloading two Stream Analytics alert blobs, not the original binary files.
- `simulator-transcript-telemetry.json` is the 20-message completed test (device ID, message ID, temperature and test flags only) transcribed from the simulator console. It excludes the interrupted trial runs. It does not include IoT Hub system properties, which were not part of the simulator console.
- The separate synthetic manual blob workflow test and older machine-01 trial are excluded from the 20-message totals.
- The original raw blob files remain on the author's Windows PC; this repository does not claim a byte-for-byte raw blob comparison.
- `temperature-readings.png` is a derived chart of the 20 transcribed temperature readings by each device's message sequence. The red ring denotes readings strictly above 30°C, and orange diamonds denote the three deliberately injected overheating samples; message sequence is not a shared timestamp axis.
- `cosmos-device-summary.png` and `gmail-alert-inbox.png` are authentic, cropped screenshots showing only relevant output. The Gmail crop includes five message subjects from the two Stream Analytics blob names; it is not an event-by-event delivery count.
- `plot_temperatures.py` regenerates the derived chart using matplotlib.
