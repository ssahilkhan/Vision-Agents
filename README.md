# Vision-Agents (Open Vision Agents)

![Progress](https://progress-bar.dev/30)

Real-time multi-modal vision AI agents — watch, listen, and understand video.

## Tech Stack

- **Python** — Core framework & SDK
- **PyTorch** — Video processors (YOLO, custom models)
- **Stream Video** — Ultra-low-latency WebRTC edge network

## Features

- True real-time video AI via WebRTC
- Pluggable processor pipeline (YOLO, Roboflow, ONNX, etc.)
- Turn detection & voice activity detection
- Speech ↔ Text ↔ Speech loops
- Tool / function calling
- Built-in memory via Stream Chat

## Roadmap

### 0.1 — First Release

- [x] 10+ out-of-the-box integrations
- [x] Video processors
- [x] Native Stream Chat memory
- [x] MCP & function calling (Gemini, OpenAI)
- [x] Realtime WebRTC video/voice with GPT Realtime

### Coming Soon

- [ ] Improved Python WebRTC library
- [ ] Hosting & production deployment example
- [ ] More built-in YOLO processors
- [ ] Roboflow support
- [ ] Computer use support
- [ ] AI avatar integrations (Tavus)
- [ ] QWen3 vision support
- [ ] Buffered video capture
- [ ] Moondream vision

## Quick Start

```bash
uv add vision-agents
```

See [DEVELOPMENT.md](DEVELOPMENT.md) for local setup.

## License

MIT
