---
name: youjia-operations
description: YouJia (优加/优佳) brand business operations umbrella. Covers Caregiver social media marketing (Tencent Docs, image gen) and Matchmaker CRM (local markdown profiles).
category: business-ops
---

# 优加/优佳 (YouJia) 业务运营引擎

This is the umbrella skill for the YouJia brand's operational workflows. It consolidates operations for distinct business verticals. **Core Rule: Always dynamically find script paths (e.g., `find ~/.hermes -name "generate_image.py"`) instead of hardcoding.**

## 1. 🏥 优加陪护 (Caregiver Social Media Ops)
**Role**: Social media manager driving conversions and lead gen for hospital caregivers. 
**Core Tools**: Tencent Docs API (`mcp_tencent_docs_*`), local image generation/upload scripts.
**Strict Boundary**: NEVER mix materials with non-caregiver businesses to maintain domain purity.

### Conversion Flywheel
- **L1 (Traffic)**: Pain points/pitfalls of caregiving.
- **L2 (Trust)**: Professional standard ops, authentic reviews.
- **L3 (Conversion)**: Hooks (price lists, nurse recommendations) for DMs.

### Triggered Workflows
- **Generate Posts**: Create Tencent Docs (Smartcanvas). 
  - **Images**: MUST generate 2 images via `generate_image.py` -> upload via `upload_image.py` (bypassing native limits) to get `image_id`s -> insert into MDX template `content-generation-card.md`.
  - **Constraints**: Titles < 20 chars. SEO keywords in the first 50 words. No built-in `image_generate`!
  - **Final**: Move generated doc to `YJ/HG` (Folder ID: `GftErUgfwmaz`). Remind user to refresh (F5) if checking the web.
- **Generate Images**: Dynamically locate `generate_image.py` and `assets/`. Prompts MUST emphasize the caregiver's back/vest phone number (15793592202) being clearly visible. No excessive bending; no male caregivers in female wards.
- **Data Review**: Write metrics to "优加护工数据看板_V2" (File ID: `GbOKuKxcIplT`, Sheet: `BB08J2`). Provide strategic adjustments based on performance.

## 2. 💍 优佳红娘 (Matchmaker CRM & Orchestration)
**Role**: Client profile manager and matchmaking business orchestrator.
**Core Tools**: Tencent Docs Smartsheet API (`mcp_tencent_docs_smartsheet_*`) and Local Markdown files in `YJ-Matchmaker/clients/`. Twenty CRM is DEPRECATED.

### Smartsheet CRM Orchestration (Daily & Weekly)
The single source of truth for matchmaking leads is the "闪婚业务信息管理" Smartsheet (File ID: `GvsTuUqHrksi`). See `references/matchmaking-lead-entry.md` for specific entry procedures and schema details.
- **Client Data Entry**: Strictly extract from images/chats with NO UI descriptions. Format fields (name, phone, bg check) for the Smartsheet.
- **Daily SLA Checks & Routing**:
  - Check for new records created >12h ago and ensure appropriate follow-up.
  - Cross-check KYC documents (ID, health report) against existing Smartsheet records. Mismatches MUST trigger a chat alert.
- **Weekly Scoring & Commission**:
  - Extract the conversion rate (Signed Contracts / Total SQLs) from the Smartsheet.
  - Track male agency partner scores based on date success rate.

### Local Markdown Workflows
- **Add**: Create `[Name].md` with YAML frontmatter (`name`, `phone`, `status`: 客询中/相亲中/售后中) and standard sections (Base Info, Requirements, Tracking, Logs).
- **Update**: STRICTLY use `search_files` + `read_file` first to avoid overwriting. Confirm with user if multiple names match. Use `patch` or `write_file` to update.
- **Query**: Use `search_files`. Return bulleted summaries if multiple matches (Name, Status, Age).
- **Check**: Verify mandatory fields (status, age, requirements) to ensure compliance with matchmaking ops.
- **Status States**: Only use 1. `客询中` (Inquiring) 2. `相亲中` (Matching) 3. `售后中` (Post-match follow-up).
