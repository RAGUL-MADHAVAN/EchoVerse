# utils/rewrite_model.py
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

model_path = "./models/granite-1b"
tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
model = AutoModelForCausalLM.from_pretrained(model_path, local_files_only=True)

# Create pipeline
text_generator = pipeline("text-generation", model=model, tokenizer=tokenizer)

def rewrite_text(text, tone="Neutral", max_length=100):
    """
    Rewrites input text in the specified tone using Granite model.
    Keeps close to original meaning, no story expansion.
    """
    if tone.lower() == "neutral":
        prompt = f"Rewrite this sentence concisely, without adding extra details:\n{text}\nRewritten:"
    elif tone.lower() == "suspenseful":
        prompt = f"Rewrite this sentence in a suspenseful tone, but keep the meaning. Do not add characters or extra storylines:\n{text}\nRewritten:"
    elif tone.lower() == "inspiring":
        prompt = f"Rewrite this sentence in an inspiring, motivational tone, but keep the meaning concise:\n{text}\nRewritten:"
    else:
        prompt = f"Rewrite this sentence in a {tone} tone, without adding details:\n{text}\nRewritten:"

    result = text_generator(
        prompt,
        max_length=max_length,
        do_sample=False,   # <- removes randomness
        temperature=0.0,   # <- deterministic
        top_p=1.0
    )

    rewritten_text = result[0]["generated_text"]

    # Clean: strip the prompt part if echoed back
    if rewritten_text.startswith(prompt):
        rewritten_text = rewritten_text[len(prompt):].strip()

    return rewritten_text or text
