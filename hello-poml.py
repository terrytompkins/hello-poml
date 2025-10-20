from poml import render
from pathlib import Path

vars = {"topic": "heartworm prevention", "test_name": "SNAP 4Dx"}
poml_text = Path("client_message_generator.poml").read_text(encoding="utf-8")
prompt = render(poml_text, variables=vars, base_dir=".")
print(prompt)  # send to your LLM client next
