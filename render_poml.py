#!/usr/bin/env python3
# render_poml.py
import sys, json
from poml import poml  # <- this is the function you want

def main():
    if len(sys.argv) < 2:
        print("Usage: python render_poml.py <file.poml> [json-vars]")
        sys.exit(1)

    markup_or_path = sys.argv[1]                 # path to .poml OR raw POML string
    vars_json = sys.argv[2] if len(sys.argv) > 2 else "{}"
    context = json.loads(vars_json)

    # format="raw" returns the composed prompt text;
    # set chat=False if you want a single string (not chat messages).
    result = poml(markup_or_path, context=context, format="raw", chat=False)

    # If you prefer OpenAI Chat format instead, use: format="openai_chat" (chat=True default)
    # result = poml(markup_or_path, context=context, format="openai_chat")

    print(result)

if __name__ == "__main__":
    main()
