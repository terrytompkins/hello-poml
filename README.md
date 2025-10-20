# POML Samples Collection

A collection of practical examples demonstrating the POML (Prompt Markup Language) framework for creating structured, reusable prompts for large language models.

## What is POML?

POML is a markup language that allows you to create structured prompts with variables, data sources, and clear formatting. It's designed to make prompt engineering more maintainable and reusable.

## Project Structure

This repository contains several example POML files demonstrating different use cases:

- **`simple_explain.poml`** - Basic variable substitution example
- **`client_message_generator.poml`** - Veterinary client communication with document integration
- **`lab_result_summary.poml`** - Medical lab results analysis with CSV data
- **`multi_item_review.poml`** - Product review automation with JSON data
- **`hello-poml.py`** - Simple Python script showing basic POML usage
- **`render_poml.py`** - Command-line tool for rendering POML files

## Setup

### Prerequisites

- Python 3.7+
- pip

### Installation

1. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd poml_samples_20251019_1201
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install poml
   ```

## Usage Examples

### Basic Variable Substitution

```bash
python hello-poml.py
```

This demonstrates how to use variables in POML templates.

### Command Line Rendering

Use the `render_poml.py` script to render any POML file:

```bash
# Basic usage
python render_poml.py simple_explain.poml

# With variables
python render_poml.py simple_explain.poml '{"topic": "machine learning"}'

# Render lab results with CSV data
python render_poml.py lab_result_summary.poml
```

### Programmatic Usage

```python
from poml import render
from pathlib import Path

# Load and render a POML file
vars = {"topic": "heartworm prevention", "test_name": "SNAP 4Dx"}
poml_text = Path("client_message_generator.poml").read_text(encoding="utf-8")
prompt = render(poml_text, variables=vars, base_dir=".")
print(prompt)
```

## Sample Files

### Data Files

- **`cbc_sample.csv`** - Sample complete blood count data for lab analysis
- **`orders.csv`** - Sample order data
- **`products.json`** - Sample product data for review automation
- **`clinic_policy_excerpt.txt`** - Sample policy document for client communication

### POML Templates

Each `.poml` file demonstrates different POML features:

1. **Variable substitution** (`{{ variable_name }}`)
2. **Data source integration** (`<table src="file.csv" />`)
3. **Document inclusion** (`<document src="file.txt" />`)
4. **Conditional logic** (`<p for="item in items">`)
5. **Output formatting** (`<output-format>`)

## Key POML Features Demonstrated

- **Roles and Tasks**: Define clear AI roles and specific tasks
- **Data Integration**: Include CSV, JSON, and text files directly in prompts
- **Variable Substitution**: Use template variables for dynamic content
- **Output Formatting**: Specify desired output structure and format
- **Conditional Logic**: Iterate over data and apply conditional formatting

## Contributing

Feel free to add more POML examples or improve existing ones. When adding new samples:

1. Include a descriptive filename
2. Add comments explaining the POML features used
3. Provide sample data files if needed
4. Update this README with a brief description

## License

This project is open source and available under the [MIT License](LICENSE).

## Resources

- [POML Documentation](https://microsoft.github.io/poml/stable/)
- [POML GitHub Repository](https://github.com/microsoft/poml)
- [Prompt Engineering Best Practices](https://platform.openai.com/docs/guides/prompt-engineering)
