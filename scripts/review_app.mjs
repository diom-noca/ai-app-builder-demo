#!/usr/bin/env node
/** Record a vendor review decision from the fictional sample queue. */
import { mkdirSync, readFileSync, writeFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const samplePath = join(root, "demo/sample-data/sample.json");
const output = join(root, "demo/output");

function dump(payload) {
  return JSON.stringify(payload, null, 2) + "\n";
}

const data = JSON.parse(readFileSync(samplePath, "utf8"));
mkdirSync(output, { recursive: true });
const queue = {
  app: data.app,
  submissions: data.submissions.map((item) => ({
    id: item.id,
    company: item.company,
    country: item.country,
    submitted: item.submitted,
    documents: item.documents,
    status: item.status,
  })),
};
writeFileSync(join(output, "queue.json"), dump(queue));
console.log("wrote demo/output/queue.json");

const [action, submissionId] = process.argv.slice(2);
if (!action) process.exit(0);
if (!["approve", "request-changes"].includes(action) || !submissionId) {
  console.error("Usage: node scripts/review_app.mjs [approve|request-changes <id>]");
  process.exit(1);
}
const match = data.submissions.find((item) => item.id === submissionId);
if (!match) {
  console.error(`Unknown submission. Use one of: ${data.submissions.map((item) => item.id).join(", ")}`);
  process.exit(1);
}
const record = {
  id: match.id,
  company: match.company,
  action,
  documents: match.documents,
};
const reviewsPath = join(output, "reviews.json");
const reviews = existsSync(reviewsPath) ? JSON.parse(readFileSync(reviewsPath, "utf8")) : [];
reviews.push(record);
writeFileSync(reviewsPath, JSON.stringify(reviews, null, 2) + "\n");
console.log(`wrote demo/output/reviews.json (${action} ${submissionId})`);
