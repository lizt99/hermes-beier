---
name: matchmaking-lead-entry
description: "Standard operating procedure for parsing female client profiles and creating records exclusively in Twenty CRM."
version: 3.0.0
author: Hermes Agent
license: MIT
---

# Matchmaking Client Data Entry (单边女客信息录入 SOP)

This skill defines the standard workflow for ingesting new matchmaking clients (specifically female clients) from images or chat text into Twenty CRM.

**🚨 SYSTEM OF RECORD**: Twenty CRM is the SINGLE SOURCE OF TRUTH (SSOT). Tencent Docs Smartsheet is fully deprecated. Do not write to Tencent Docs for this workflow.

## Core System: Twenty CRM
All records go into Twenty CRM via the `execute_code` Python fallback snippet (since MCP might not load in cron) or `mcp_twenty_execute_tool` if available.

## Workflow Steps

### 1. Data Extraction (CRITICAL PITFALL)
When the user provides a profile image, ID card, or chat screenshot:
- Use `vision_analyze` to extract the fields or transcribe the chat.
- **🚨 CRITICAL: NO UI DESCRIPTIONS.** The vision model is highly prone to outputting English translations and UI descriptions. You MUST use a strict prompt like: `Please ONLY output the raw Chinese text from the image. DO NOT add any English description or commentary. ONLY the transcribed text.`
- **OCR Alternative**: If using `mcp_tencent_docs_ocr_extract` (recommended for dense Chinese text), do NOT pass local file paths to `image_url` (it fails with 'unsupported protocol scheme'). You must read the local image in Python, encode to base64, and pass it to the `image_base64` argument instead.

### 2. Format Data for Twenty CRM
Prepare the extracted data to match the CRM schema:
- `Person`: name (firstName, lastName), leadStatus, location, jobTitle, income, maritalStatus, education, personality, height, weight.
- **🚨 PITFALL (Data Types)**: `height` and `weight` MUST be cast to numbers (e.g., `165`, not `"165"`). `acceptFarMarriage` MUST be boolean (`true`, not `"是"`).
- **🚨 PITFALL (Weight Units - 斤 vs kg)**: Chinese clients almost always report weight in "斤" (e.g., "105"). You MUST convert "斤" to "kg" (divide by 2, e.g., 52.5) before saving to the CRM's weight field. Do not blindly save "105" as "105kg" (which would be severely overweight).
- `Opportunity`: Linked to Person (`pointOfContactId`). Name should be "Name - 闪婚需求". Stage defaults to "NEW".
- `Note`: Create a note with the background/chat context and link to the Person via `noteTarget`.

### 3. Insert Record into Twenty CRM
Use `execute_code` with the Python fallback snippet (`templates/mcp_cron_fallback.py` found in the orchestrator skill) to insert:
1. Create a `Person` object.
2. Create an `Opportunity` object linked to the Person.
3. Create a `Note` object and link it using `NoteTarget`.

### 4. KYC Document Processing & Cross-Checking
When a user uploads a KYC document (ID card, health report):
1. Extract facts strictly using `vision_analyze` (NO UI descriptions).
2. Read existing records from Twenty CRM.
3. Cross-check the extracted facts (e.g., age from ID card vs. previously recorded age).
4. Update the Person record in Twenty CRM using `update_one_person`.
5. If there is a mismatch (e.g., age falsified), alert the team in the chat immediately.
