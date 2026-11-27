---
name: image-generation-fallbacks
description: "Standard workflows and pitfalls when text-to-image tools fail due to missing API keys."
version: 1.0.0
---

# Image Generation Fallbacks

When the default `image_generate` tool or other image capabilities fail (usually due to a missing `FAL_KEY` or environment variables), follow these fallback procedures rather than repeatedly attempting broken external APIs.

## Pitfalls (Do Not Use These)
- **Do NOT use `image.pollinations.ai` as a free fallback:** Unauthenticated programmatic requests (via `curl` or Python `urllib`/`requests`) now return `HTTP 402: Payment Required`. It is no longer a viable zero-config fallback.
- **Do NOT attempt unauthenticated Unsplash API calls:** Searching for placeholder images via `api.unsplash.com` without a valid `client_id` will fail with an invalid token error.
- **Do NOT waste time searching for free programmatic image APIs:** Most are highly rate-limited, require registration, or have been discontinued.

## The Standard Fallback Workflow (Manual Delegation)
If the system lacks API keys and the user cannot provide them, **pivot immediately to manual delegation**:

1. **Acknowledge the limitation:** Explain clearly that the internal drawing tools lack the necessary API keys (e.g., "小画笔没墨了").
2. **Draft a ready-to-use Prompt:** Write a highly detailed, ready-to-copy prompt in the user's native language (e.g., Chinese).
3. **Recommend Local/Free Tools:** Instruct the user to paste the prompt into accessible, free, consumer-facing AI tools (e.g., Doubao 豆包, Tongyi Qianwen 通义千问, Kimi, or Midjourney).

### Prompt Crafting Guidelines for AI Assets
When writing the manual prompt for the user, ensure it is highly structured:
- **Subject & Composition:** Clearly describe the main entity, clothing, and posture.
- **Background:** Specify the background (e.g., "干净的纯色暖色渐变背景" for avatars to ensure high legibility at small sizes).
- **Style Specification:** Define the visual style explicitly (e.g., "高质量3D卡通质感", "现代扁平插画风", "类似泡泡玛特的精致盲盒风格").
- **Compliance & Negative Constraints:** Explicitly state what MUST NOT be generated. For regulated industries (like matchmaking or medical), strictly exclude compliance-banned visuals or text (e.g., "画面里绝对不能出现文字", "绝对不能出现结婚证").