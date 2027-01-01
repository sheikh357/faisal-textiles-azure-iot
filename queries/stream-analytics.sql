-- Actual deployed SQL. Input and output aliases must match the job.
SELECT *
INTO [raw]
FROM [iot-younas-faisal];

SELECT
    IoTHub.ConnectionDeviceId AS deviceId,
    temperature,
    humidity,
    EventEnqueuedUtcTime
INTO [alerts]
FROM [iot-younas-faisal]
WHERE temperature > 30;

SELECT
    IoTHub.ConnectionDeviceId AS deviceId,
    AVG(temperature) AS avgTemp,
    MAX(temperature) AS maxTemp,
    COUNT(*) AS readings,
    System.Timestamp() AS windowEnd
INTO [machine-avg]
FROM [iot-younas-faisal]
GROUP BY IoTHub.ConnectionDeviceId, TumblingWindow(minute, 1);
