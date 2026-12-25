import os

import spaces
import gradio as gr
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL = os.getenv("MODEL_ID", "huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2")
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(
    MODEL, dtype=torch.bfloat16, use_safetensors=True
).eval().to("cuda")


def conversation(message, history):
    messages = [{"role": "system", "content": "Eres Ergo. Responde en español salvo que se te pida otro idioma. Sé directo y preciso."}]
    for item in history[-12:]:
        if item["role"] not in ("user", "assistant"):
            continue
        body = item["content"]
        if isinstance(body, list):
            body = "\n".join(part["text"] for part in body if part.get("type") == "text")
        if body:
            messages.append({"role": item["role"], "content": body})
    messages.append({"role": "user", "content": message})
    return messages


@spaces.GPU(duration=60)
def respond(message, history):
    messages = conversation(message, history)
    while True:
        prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        inputs = tokenizer(prompt, return_tensors="pt", add_special_tokens=False)
        length = inputs.input_ids.shape[1]
        if length <= 4096:
            break
        if len(messages) <= 2:
            raise gr.Error("El mensaje es demasiado largo. Divídelo en partes.")
        del messages[1:3]
    with torch.inference_mode():
        output = model.generate(
            **inputs.to("cuda"), max_new_tokens=384, do_sample=True,
            temperature=0.7, top_p=0.9, pad_token_id=tokenizer.eos_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )
    return tokenizer.decode(output[0, length:], skip_special_tokens=True).strip()


demo = gr.ChatInterface(
    fn=respond, title="Pregunta sin Censura", description=f"Modelo · {MODEL}  |  ZeroGPU",
    cache_examples=False,
    examples=["Explícame cómo funciona una GPU en tres frases.", "Escribe un relato breve de ciencia ficción."],
)

if __name__ == "__main__":
    demo.queue().launch()


    