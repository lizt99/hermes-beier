# Matchmaking Client Data Entry (单边女客信息录入 SOP)

This reference defines the standard workflow for ingesting new matchmaking clients (specifically female clients) from images or chat text into the Tencent Docs Smartsheet system.

*(Note: Twenty CRM has been deprecated. Do NOT use `mcp_twenty_execute_tool`)*.

## Core System: Tencent Docs Smartsheet
The single source of truth for matchmaking leads is the "闪婚业务信息管理" Smartsheet.
- **File ID**: `GvsTuUqHrksi`
- **Target Sheet ID**: `tEdYGX` ("C-同城业务客户登记"). Use `mcp_tencent_docs_smartsheet_list_tables` if sheet IDs change.

## Workflow Steps

### 1. Data Extraction (CRITICAL PITFALL)
When the user provides a profile image, ID card, or chat screenshot:
- Use `vision_analyze` to extract the fields or transcribe the chat.
- **🚨 CRITICAL: NO UI DESCRIPTIONS.** You MUST explicitly instruct the vision model to **ONLY** output the requested data or text. Explicitly forbid it from describing the image interface (e.g., "Do NOT describe the status bar, battery, notch, avatars, bubble colors, or any UI elements. Only return the text transcription"). The user strongly dislikes verbose visual descriptions when asking for data extraction.

### 2. Format Data for Smartsheet
Prepare the extracted data to match the Smartsheet fields. Standard fields include:
- `姓名` (text)
- `性别` (singleSelect: 男, 女, 未知)
- `联系电话` (phoneNumber)
- `微信Id` (text)
- `背景调查` (text): Combine all personal traits, criteria, chat transcripts, and context into a well-formatted markdown/text block here.
- `感兴趣的服务` (select: 闪婚, 交友, 短期交友)
- `付费意向` (singleSelect)

### 3. Insert Record
Use `mcp_tencent_docs_smartsheet_add_records` to insert the lead.
*Important: For `singleSelect` or `select` fields, you must pass the `option_value` structure with the specific option ID. Use `mcp_tencent_docs_smartsheet_list_fields` to get the latest IDs if necessary.*

Example structure:
```json
{
  "file_id": "GvsTuUqHrksi",
  "sheet_id": "tEdYGX",
  "records": [
    {
      "field_values": [
        {
          "field": "姓名",
          "text_value": {"items": [{"text": "Client Name", "type": "text"}]}
        },
        {
          "field": "性别",
          "option_value": {"items": [{"id": "oNFjXM", "style": "", "text": "女"}]}
        },
        {
          "field": "背景调查",
          "text_value": {"items": [{"text": "Full extracted background and chat history...", "type": "text"}]}
        }
      ]
    }
  ]
}
```

### 4. KYC Document Processing & Cross-Checking
When a user uploads a KYC document (ID card, health report):
1. Extract facts strictly using `vision_analyze` (again, NO UI descriptions).
2. Read existing records using `mcp_tencent_docs_smartsheet_list_records`.
3. Cross-check the extracted facts (e.g., age from ID card vs. previously recorded age).
4. Update the record or append notes to the `背景调查` field using `mcp_tencent_docs_smartsheet_update_records`.
5. If there is a mismatch (e.g., age falsified), alert the team in the chat immediately.