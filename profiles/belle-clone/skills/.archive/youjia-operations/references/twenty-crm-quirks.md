# Twenty CRM API Quirks & Troubleshooting

- **Schema Requirements:** Database tools like `find_many_opportunities` and `find_many_people` strictly require a `select` argument (an array of fields to return, e.g., `["id", "name", "leadStatus"]`). Avoid `["*"]` as it may fail. Additionally, internal relationship IDs like `owner_id` or `createdBy_id` are generally invalid on the base object; request the relationship name (e.g., `createdBy`) instead.
- **Filtering:** Filters must be passed as top-level arguments (e.g., `{"leadStatus": {"eq": "SQL"}}`). Do NOT wrap them in a `filter` object.
- **Date-Time Formats:** When filtering by dates (e.g., `createdAt`), Twenty CRM strictly expects the format `YYYY-MM-DDTHH:mm:ssZ`. Standard Python `.isoformat()` with fractional seconds or `+00:00` offset will fail. Use `.strftime('%Y-%m-%dT%H:%M:%SZ')` instead.
- **Cron Fallback:** If `mcp_twenty_*` tools fail to load in headless/cron environments, parse the agent config file (check `~/.hermes/config.yaml` or `~/.hermes/profiles/*/config.yaml`) for the `twenty` server URL and headers. Use Python's `urllib.request` to send raw JSON-RPC POST requests (method: `tools/call`, params: `{"name": "execute_tool", "arguments": {"toolName": "<target_tool>", "arguments": {...}}}`). Note the camelCase `toolName`; using `tool_name` will fail with a confusing "Cannot read properties of undefined" error.

### CRM Meta Data Reference
- `Person` custom fields: `birthDate`, `maritalStatus`, `height`, `education`, `leadStatus`
- `Opportunity` custom fields: `matchResult`
- `Company` custom fields: `partnerScore`, `companyType`
