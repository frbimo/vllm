# 🚀 Local Model Serving with vLLM

## TL;DR

Install huggingface cli, download the model, run vLLM server using `run.sh`
---

This guide outlines the steps to download a model from Hugging Face and serve it locally using the **vLLM** API server.

---

## Prerequisites (Install vLLM)

Before proceeding, ensure you have **vLLM** installed in your Python environment.

```bash
pip install vllm
```

## 1. Model Selection and Identification
The first step is to choose the model you want to run and identify its Hugging Face URI.

Find Your Model: Go to Hugging Face Models and select your model.

Identify the <model> URI: This is the path after https://huggingface.co/.

```
Full URL	https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
Model URI (<model>)	Qwen/Qwen3-4B-Instruct-2507
```

## 2. Install Hugging Face CLI
```bash
curl -LsSf [https://hf.co/cli/install.sh](https://hf.co/cli/install.sh) | sh
```

## 3. Download the Model Locally
```
hf download <model> --local-dir <name_of_local_dir>/

# Example:
hf download Qwen/Qwen3-4B-Instruct-2507 --local-dir qwen-3b/
```

## 4. Run the vLLM API Server
```
# Run the server, replacing <name_of_local_dir> with your folder name
python -m vllm.entrypoints.openai.api_server --model <name_of_local_dir>

# Example:
python -m vllm.entrypoints.openai.api_server --model ./qwen-3b
```


## 5. Use it on llm client
Using OpenAI library, you need to put value of `--model` you used when you run the vLLM API Server to the `model` in client definition .
```
resp = client.chat.completions.create(
    model="./qwen-3b",
    messages=[{"role": "system", "content": sys_msg}, 
     {"role": "user", "content": user_msg},
     ],
    temperature=0.2,
    max_tokens=1024,
)
```

