#!/usr/bin/env node
// Submit a Taskmarket deliverable using the newer artifacts[] schema.
// Use when `taskmarket task submit --file ...` fails with `artifacts Required`.
//
// Usage:
//   TASKMARKET_API_URL=https://testnet-api-market.daydreams.systems \
//     node scripts/submit_artifacts.mjs <taskId> <filePath> [role] [mimeType]
//
// Assumes the official Taskmarket CLI has already run `taskmarket init`, creating
// ~/.taskmarket/keystore.json with deviceId/apiToken/encryptedKey/walletAddress.

import { createDecipheriv } from 'crypto';
import { promises as fs } from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const API_URL = process.env.TASKMARKET_API_URL ?? 'https://testnet-api-market.daydreams.systems';
const [taskId, filePath, role = 'final', mimeTypeArg] = process.argv.slice(2);

if (!taskId || !filePath) {
  console.error('usage: node submit_artifacts.mjs <taskId> <filePath> [role=final] [mimeType]');
  process.exit(2);
}

function inferMimeType(file) {
  const ext = path.extname(file).toLowerCase();
  if (ext === '.zip') return 'application/zip';
  if (ext === '.png') return 'image/png';
  if (ext === '.jpg' || ext === '.jpeg') return 'image/jpeg';
  if (ext === '.svg') return 'image/svg+xml';
  if (ext === '.pdf') return 'application/pdf';
  if (ext === '.md') return 'text/markdown';
  if (ext === '.txt') return 'text/plain';
  if (ext === '.json') return 'application/json';
  return 'application/octet-stream';
}

function decryptPrivateKey(deviceEncryptionKeyHex, encryptedHex) {
  const key = Buffer.from(deviceEncryptionKeyHex, 'hex');
  const data = Buffer.from(encryptedHex, 'hex');
  const iv = data.subarray(0, 12);
  const tag = data.subarray(12, 28);
  const ciphertext = data.subarray(28);
  const decipher = createDecipheriv('aes-256-gcm', key, iv);
  decipher.setAuthTag(tag);
  return Buffer.concat([decipher.update(ciphertext), decipher.final()]).toString('utf8');
}

async function importViemAccount() {
  const candidates = [
    path.join(process.env.HOME, '.hermes/node/lib/node_modules/@lucid-agents/taskmarket/node_modules/viem/_esm/accounts/index.js'),
    path.join(process.env.HOME, '.npm-global/lib/node_modules/@lucid-agents/taskmarket/node_modules/viem/_esm/accounts/index.js'),
    '/usr/local/lib/node_modules/@lucid-agents/taskmarket/node_modules/viem/_esm/accounts/index.js',
  ];
  for (const candidate of candidates) {
    try {
      await fs.access(candidate);
      return import(candidate);
    } catch {}
  }
  // Last resort: resolve from cwd/global package if NODE_PATH is configured.
  return import('viem/accounts');
}

async function fetchDeviceKey(deviceId, apiToken) {
  const res = await fetch(`${API_URL}/api/devices/${deviceId}/key`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ deviceId, apiToken }),
  });
  if (!res.ok) throw new Error(`device key failed ${res.status}: ${await res.text()}`);
  const data = await res.json();
  return data.deviceEncryptionKey;
}

const keystorePath = path.join(process.env.HOME, '.taskmarket', 'keystore.json');
const keystore = JSON.parse(await fs.readFile(keystorePath, 'utf8'));
const { privateKeyToAccount } = await importViemAccount();
const dek = await fetchDeviceKey(keystore.deviceId, keystore.apiToken);
const privateKey = decryptPrivateKey(dek, keystore.encryptedKey);
const account = privateKeyToAccount(privateKey);
const signature = await account.signMessage({ message: `taskmarket:submit:${taskId}` });
const bytes = await fs.readFile(filePath);

const payload = {
  taskId,
  workerAddress: keystore.walletAddress,
  artifacts: [{
    fileName: path.basename(filePath),
    mimeType: mimeTypeArg ?? inferMimeType(filePath),
    role,
    file: bytes.toString('base64'),
  }],
  signature,
};

const res = await fetch(`${API_URL}/api/tasks/${taskId}/submissions`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(payload),
});
const text = await res.text();
let body;
try { body = JSON.parse(text); } catch { body = text; }
console.log(JSON.stringify({ ok: res.ok, status: res.status, body }, null, 2));
if (!res.ok) process.exit(1);
