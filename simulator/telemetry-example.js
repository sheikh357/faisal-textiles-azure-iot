// Sanitized browser-simulator example (reconstructed from documented behavior).
// Use the simulator's supplied BME280 initialization or replace readSensor()
// with your simulator's sensor method. Do not commit a real connection string.
const { Client } = require('azure-iot-device');
const { Message } = require('azure-iot-device');
const { Mqtt } = require('azure-iot-device-mqtt');
const connectionString = process.env.IOT_DEVICE_CONNECTION_STRING;
const deviceId = process.env.IOT_DEVICE_ID || 'loom-01'; // use loom-02 in a separate terminal
const client = Client.fromConnectionString(connectionString, Mqtt);
const intervalMs = 30000;
let n = 0;
function readSensor() {
  // Standalone synthetic fallback, not the original BME280 implementation.
  return {temperature: 20 + 12 * Math.random(), humidity: 60 + 20 * Math.random()};
}
function send() {
  n++;
  const data = readSensor();
  const testOverheat = deviceId === 'loom-02' && n % 3 === 0;
  if (testOverheat) data.temperature = 35.5;
  const payload = {...data, messageId:n, deviceId, simulated:true, testOverheat};
  const msg = new Message(JSON.stringify(payload));
  msg.contentType = 'application/json';
  msg.contentEncoding = 'utf-8';
  client.sendEvent(msg, err => {
    if (err) { console.error(err.message); client.close(); return; }
    console.log('Sent:', JSON.stringify(payload));
    if (n < 10) setTimeout(send, intervalMs); else client.close();
  });
}
if (!connectionString || !connectionString.includes(`DeviceId=${deviceId};`)) throw Error('Configure a unique device connection string matching IOT_DEVICE_ID locally.');
client.open(err => {if (err) throw err; send();});
