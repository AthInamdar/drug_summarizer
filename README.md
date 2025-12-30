# drug_summarizer

A lightweight toolkit for extracting, normalizing, and generating concise summaries of drug information from structured and unstructured sources. Useful for researchers, clinicians, or developers who want quick, readable overviews of drug properties, indications, dosage, adverse effects, interactions, and more.

> Summary-first outputs designed to speed up literature review, patient education material creation, and clinical decision support prototypes.

## Features

- Parse and summarize drug information from plain text, product labels, and structured sources (CSV/JSON).
- Normalize common fields (drug name, class, indications, dosage, adverse effects, interactions).
- Configurable summary length and verbosity levels (short, medium, long).
- Pluggable backends: run with local models or connect to hosted NLP services / LLMs.
- Optional CLI and Python library interface for integration into pipelines.

## Quick start

These are example instructions — adapt them to the structure of this repository if filenames or entry points differ.

### Requirements

- Python 3.8+ (3.10+ recommended)
- pip
- (Optional) virtualenv or venv for an isolated environment
- (Optional) access to an external language model API if you plan to use a hosted LLM backend

### Installation

Clone the repository:

```bash
git clone https://github.com/AthInamdar/drug_summarizer.git
cd drug_summarizer
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate    # macOS / Linux
.venv\Scripts\activate       # Windows (PowerShell)
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If the project uses optional features (e.g., transformer models), install extras:

```bash
pip install -r requirements-extras.txt
```

### Configuration

Create a configuration file or environment variables depending on the repo structure. Example environment variables:

- DRUG_SUMMARIZER_BACKEND=local|api
- MODEL_PATH=/path/to/local/model
- LLM_API_KEY=sk-...

You can also add a `.env` file and load it with python-dotenv if the project provides support.

## Usage

Below are example usage patterns; adjust the module / CLI names to match the repository.

### CLI

Summarize a plain text file:

```bash
# generic example
python -m drug_summarizer.cli summarize \
  --input data/label.txt \
  --output summaries/aspirin_summary.md \
  --verbosity short
```

Summarize a drug by name (using a connected knowledge backend):

```bash
python -m drug_summarizer.cli summarize \
  --drug "aspirin" \
  --verbosity medium
```

### Python API

Import and call the summarizer from your own scripts:

```python
from drug_summarizer import Summarizer, Backends

summ = Summarizer(backend=Backends.local(model_path="models/mini-model"))
text = open("data/label.txt").read()
result = summ.summarize(text, verbosity="short")

print(result)
```

## Input formats

- Plain text (.txt)
- Structured CSV/JSON with fields like `name`, `indications`, `adverse_effects`, etc.
- (Optional) PDF or Microsoft Word — if included, the repository may provide extractors that use pdfminer, PyMuPDF or similar.

## Output

- Plain text summaries
- Markdown files for human-readable reports
- Structured JSON objects containing `summary`, `highlights`, and `metadata`

Example output (JSON):

```json
{
  "name": "Aspirin",
  "summary": "Aspirin is an analgesic and antiplatelet agent used for ...",
  "highlights": ["Indications: analgesia, fever, cardiovascular prevention", "Major adverse effects: GI bleeding, hypersensitivity"],
  "metadata": {
    "source": "label.txt",
    "generated_at": "2025-12-30T12:00:00Z",
    "verbosity": "short"
  }
}
```

## Models & Backends

This project is designed to be backend-agnostic. Common options:

- Local lightweight transformer model (for offline use)
- Hosted LLM (OpenAI, Anthropic, etc.) for higher-quality prose (requires API key)
- Rule-based summarizer for predictable, deterministic output

If using a hosted API, ensure you set the required API key(s) and observe any usage/cost constraints.

## Development

Run tests:

```bash
pytest
```

Run linters and formatters:

```bash
black .
ruff .
```

Add new features behind feature flags or configuration to keep behavior predictable for existing users.

## Contributing

Contributions are welcome! Suggested workflow:

1. Fork the repository
2. Create a feature branch: git checkout -b feat/my-feature
3. Add tests and documentation
4. Open a pull request describing your changes

Please follow the repository's coding style (PEP8 / Black) and include tests for new functionality.

## Roadmap / Ideas

- Add web UI for interactive summarization and export
- Expand extraction capabilities: more robust PDF and image OCR
- Add fine-tuning scripts for medical-domain summarization
- Build a small knowledge graph of drugs and interactions for richer outputs

## Troubleshooting

- If summaries are too brief, increase verbosity or provide richer input text.
- If using an API backend, check your API key and network connectivity.
- For inconsistent extraction from PDFs, try converting to text with a more robust extractor.

## License

Add an appropriate license (e.g., MIT, Apache-2.0). If not decided, include one before public distribution.

## Acknowledgements

- [Project dependencies] — list libraries such as Hugging Face Transformers, spaCy, scikit-learn, etc., as appropriate.
- Clinical resources or datasets that informed the summaries (include license/attribution when used).

## Contact

Maintainer: AthInamdar  
Repository: https://github.com/AthInamdar/drug_summarizer

If you'd like me to tailor this README to match the repo's actual files (entrypoints, CLI names, examples), give me permission to inspect the repository and I will generate a README that references existing modules, commands, and configuration files exactly.
