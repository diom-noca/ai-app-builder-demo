# Build a vendor document review app from a prompt

[Noca Apps (Prompt to App)](https://noca.ai/prompt-to-app/) turns a natural-language prompt into a business web app, including internal tools and portals. This demo is that prompt and the [live review app](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91392a4207706537e6e51118a650a1dced59bfb2f61) Noca published from it.

## What the demo does

Open the live app and review one of three fictional vendors: Harbor Analytics GmbH, Northwind Retail Inc., or Lumen Freight LLC. Check the document list, approve the submission or request changes, then download the review record.

The companies are not real customers. This repo does not include a second copy of the app.

## Flow

```mermaid
flowchart LR
  prompt[Prompt in Noca Apps] --> app[Published review app]
  app --> decision[Approve or request changes]
  decision --> file[Download review record]
```

## Quick start

1. Open the live demo: https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91392a4207706537e6e51118a650a1dced59bfb2f61
2. Open a vendor, review the checklist, choose approve or request changes, and download the record.
3. Create a free Noca account and paste the prompt below to rebuild it: [sign up](https://app.noca.ai/signup?utm_source=github&utm_medium=referral&utm_campaign=ai-app-builder-demo).

## The exact prompt

```text
Create a public vendor document review app. Prefill three fictional submissions for Harbor Analytics GmbH, Northwind Retail Inc., and Lumen Freight LLC. A reviewer opens a submission, sees the document checklist, and approves it or requests changes. After the decision, download the review record. No login and no CRM.
```

## How it works

The prompt was pasted into Noca Apps. Noca built the review desk and published the view link above. The queue, the checklist, and the download happen in that app.

This repository stores the prompt, the product links, and the FAQ. It does not call Noca and it does not imitate the app with a local script. A screenshot or GIF of the live app can be added later. It should be a capture of this published app, not a mock.

## FAQ

### Where do I try the demo?

Open the live app linked in this repo. It is a Noca app published from the prompt. This repository does not reimplement the review desk.

### What do I do in the live app?

Open Harbor Analytics GmbH, Northwind Retail Inc., or Lumen Freight LLC. Check the document list, then approve the submission or request changes and download the review record.

### What prompt created the app?

The prompt is in demo/prompt.md and in the README. Paste that same text into Noca Apps to rebuild it. Do not commit a workspace MCP URL.

### Can I build this app from Claude or ChatGPT?

Yes, through the Noca MCP Server, using the Builder tools. Do not paste a workspace URL into this repo. Assistant setup is on the Noca MCP Server page.

### Why is there no code that calls Noca?

The published app is the demo. A local script that writes a JSON file would not show Noca Apps, so this repo keeps the prompt and the live URL instead.

### How is this different from a Retool demo?

The source of the app is the prompt in demo/prompt.md, not a hand-built component tree. Noca Apps is the product to compare with Retool. This repo does not restate the comparison page.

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
