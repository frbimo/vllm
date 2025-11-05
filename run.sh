UV_CACHE_DIR=../.uv-cache uv run python -m vllm.entrypoints.openai.api_server   --model ./qwen3-0.6b   --dtype float16   --gpu-memory-utilization 0.9   --trust-remote-code --max_model_len 2048
