from transformers import AutoTokenizer, AutoModelForCausalLM

# Local snapshot path (already downloaded by Hugging Face)
model_path = r"C:\Users\ragul\.cache\huggingface\hub\models--ibm-granite--granite-3.0-1B-A400M-Instruct\snapshots\ffec3c35bdfd97a06f0b4cd5fcc92cd9b1584445"

print("🔄 Loading Granite model from local cache...")

# Load tokenizer & model
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path)

print("✅ Granite model loaded successfully!")
