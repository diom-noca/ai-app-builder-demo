# Build a vendor document review app from a prompt

[Noca Apps (Prompt to App)](https://noca.ai/prompt-to-app/) turns a natural-language prompt into a business web app, including internal tools and portals. This demo is the prompt, the sample submissions, and the [live review app](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91392a4207706537e6e51118a650a1dced59bfb2f61).

## What the demo does

A reviewer opens one of three fictional vendors, checks the document list, and approves the submission or requests changes. Harbor Analytics GmbH, Northwind Retail Inc., and Lumen Freight LLC are not real customers.

Open the live app at https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91392a4207706537e6e51118a650a1dced59bfb2f61. The local preview does not call Noca.

## Flow

```mermaid
flowchart LR
  prompt[Prompt] --> app[Review app]
  data[Three fictional vendors] --> app
  app --> decision[Approve or request changes]
  decision --> file[Download review record]
```

## Quick start

1. Open the live demo: https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91392a4207706537e6e51118a650a1dced59bfb2f61
2. Or open `demo/preview/index.html`, or run `python3 scripts/review_app.py` or `node scripts/review_app.mjs`.
3. Record a decision with `python3 scripts/review_app.py approve harbor-analytics`.
4. Create a free Noca account and paste the prompt below: [sign up](https://app.noca.ai/signup?utm_source=github&utm_medium=referral&utm_campaign=ai-app-builder-demo).
5. Optional: copy `.env.example` to `.env`, set your own flow webhook, and run `python3 scripts/trigger_flow.py`.

## The exact prompt

```text
Create a public vendor document review app. Prefill three fictional submissions for Harbor Analytics GmbH, Northwind Retail Inc., and Lumen Freight LLC. A reviewer opens a submission, sees the document checklist, and approves it or requests changes. After the decision, download the review record. No login and no CRM.
```

## How it works

The prompt asks Noca Apps for a public review desk, not a CRM integration. Each submission has an id, a company, a country, a submitted date, and a document checklist. The local page in `demo/preview/index.html` is a static stand-in for that screen. The scripts read `demo/sample-data/sample.json` and append a decision to `demo/output/reviews.json`.

In Noca, the same prompt should produce the queue, the checklist, and a decision step that downloads the review record. A success dialog with only Done does not meet this demo. `demo/flow-spec.json` is a spec, not an exported app.

## FAQ

### How do I open the local preview?

Open demo/preview/index.html in a browser. It is a static copy of the review screen with three fictional vendors. It does not call Noca.

### How do I record a review from code?

Run python3 scripts/review_app.py or node scripts/review_app.mjs. Add approve or request-changes and a submission id, for example python3 scripts/review_app.py approve harbor-analytics. The decision is written to demo/output/reviews.json.

### What should the published app do after a decision?

Show the decision and a Download button for the review record. A dialog with only Done is not enough for this demo.

### Can I build this app from Claude or ChatGPT?

Yes, through the Noca MCP Server, using the Builder tools. Do not paste a workspace URL into this repo. Assistant setup is on the Noca MCP Server page.

### Why is there no MCP URL in this repo?

A Noca MCP URL is private to one workspace. Committing one would expose that workspace. This repo keeps the prompt, the sample data, and a local preview instead.

### How is this different from a Retool demo?

The source of the app is the prompt in demo/prompt.md, not a hand-built component tree. Noca Apps is the product to compare with Retool. This repo does not restate the comparison page.

### What should I replace before using my own data?

Replace demo/sample-data/sample.json and the matching rows in demo/preview/index.html. Do not commit customer documents, private webhook URLs, or MCP URLs. The companies in this repo are fictional.

## Related Noca products

- [Noca Apps (Prompt to App)](https://noca.ai/prompt-to-app/)
- [Internal Tool and Portal Builder](https://noca.ai/internal-tool-builder/)
- [AI Form Builder](https://noca.ai/ai-form-builder/)
- [Vibe Coding](https://noca.ai/vibe-coding/)
- Solution: [Vendor onboarding automation](https://noca.ai/solutions/vendor-onboarding/)
- Customer story: [MASA](https://noca.ai/customers/masa/)
- Comparison: [Noca vs Retool](https://noca.ai/compare/noca-vs-retool/)

## About Noca

Noca is an AI business automation platform that combines apps, forms, document generation, e-signatures, workflows, AI agents and 60+ enterprise integrations (Salesforce, NetSuite, SAP, Priority, HubSpot, monday.com and more). Teams build with natural-language prompts and run their processes from ChatGPT, Claude and Grok through the Noca MCP Server.
