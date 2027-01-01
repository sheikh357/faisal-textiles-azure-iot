# Reconstructed standalone telemetry example

The file illustrates the behavior tested in the Raspberry Pi browser simulator. It does not contain the original BME280 device driver or any credentials. Randomly generated synthetic readings differ from the historical evidence; use the JSON evidence for exact test reproduction offline.

Install the official Azure IoT Node.js packages in a local directory:

```bash
npm install azure-iot-device azure-iot-device-mqtt
```

Configure `IOT_DEVICE_ID` (`loom-01` or `loom-02`) and `IOT_DEVICE_CONNECTION_STRING` securely in the local environment, then run `node telemetry-example.js` in a separate process for each device. Never record or commit the real device connection strings. The example sends ten readings, with a 30-second interval; loom-02 injects three 35.5°C samples. A live test needs an existing IoT Hub and the configured downstream resources and can incur Azure charges.
