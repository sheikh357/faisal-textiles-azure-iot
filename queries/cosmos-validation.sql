-- Run each SELECT separately in Cosmos DB Data Explorer.
SELECT * FROM c WHERE c.maxTemp > 30

SELECT c.deviceId, COUNT(1) AS windows,
       SUM(c.readings) AS totalReadings, MAX(c.maxTemp) AS peakTemperature
FROM c
WHERE c.deviceId IN ("loom-01", "loom-02")
GROUP BY c.deviceId

SELECT c.deviceId, c.avgTemp, c.maxTemp, c.readings, c.windowEnd
FROM c
WHERE c.maxTemp > 30
AND c.deviceId IN ("loom-01", "loom-02")
