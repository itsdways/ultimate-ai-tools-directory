# Model and effort guide

This directory is **independent**; the model suggestions are editorial defaults, not empirical rankings, guarantees, or prerequisites. Most listed software works without any language model. Check the provider's current availability, pricing, hardware requirements and terms.

## Choose a working pattern before a model

| Task | Suggested starting setting | Proof to request |
|---|---|---|
| Find a tool, explain a link, draft a small edit | GPT-6.2 Sol (or an economical capable model), Medium / Standard | One source-backed result or passing targeted test. |
| Implement a normal integration or connect an SDK | GPT-6.3 Astra Medium or High / Standard | Run the actual entry point; verify inputs, outputs and errors. |
| Diagnose a difficult shader, animation, OCR, audio, data or timing fault | Astra High; use Extra High when the first focused investigation fails | Minimal failing example, before/after output, regression test. |
| Design a visually difficult scene, compare renderers, solve a persistent complex blocker | Astra Extra High or higher only when available and justified | Same camera and settings, real gameplay, actual rendering, frame measurements. |
| Complete a bounded multi-stage implementation | Persistent mode where supported; one goal with a clear stop condition | Working milestone, tests, runnable artifact and candid unverified conditions. |
| Routine batch conversion, media encoding, asset validation, indexing or scheduled jobs | Use deterministic CLI/library first; agent for orchestration only | Receipts, file hashes, failure exits and sampled output. |

Fast/Ultrafast controls token-generation speed on supported models; it is not a graphics setting or a quality upgrade. Higher effort may spend more time and usage. Persistent mode is for a continuing goal, not a reason to duplicate prompts. Settings and model access vary by plan, workspace, rollout and platform.

## A good short task

1. State the desired result and relevant constraints.
2. Provide one concrete source, example, fixture or screenshot.
3. Ask the agent to test the actual entry point and show the evidence.
4. Use the least complex toolchain that can meet the quality bar; ask for higher effort only on a specific hard problem.

### For a 3D game
"Make one convincing playable scene. Keep the visual reference and camera fixed; show the real movement, lighting, sound and performance before and after."

### For video and audio
"Build one original shot and cue, render it, inspect the actual frames and audio, then repeat the process only if the sample passes."

### For software
"Reproduce the failing behavior in a minimal test, fix the actual cause, run the regression and report what was not verified."

## Official references checked December 30, 2026

- [Models and selecting effort](https://learn.chatgpt.com/docs/models)
- [GPT-6.3 Astra](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra)
- [Long-running work and Persistent mode](https://learn.chatgpt.com/docs/long-running-work)
- [Fast and Ultrafast modes](https://learn.chatgpt.com/docs/agent-configuration/speed)
- [Browser game workflow](https://learn.chatgpt.com/use-cases/browser-games)
- [Afterlight photorealistic browser-game case study](https://developers.openai.com/blog/building-afterlight-with-astra)
- [3D world sound design](https://developers.openai.com/blog/how-to-make-your-3d-worlds-sound-better)

The directory describes what repositories are intended to do, not that every tool has been installed or benchmarked. Open-source code licenses do not automatically cover model weights, data, recordings, commercial services or outputs. Review those separately.
