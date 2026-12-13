# ChatGPT Prompt Engineering Lab

A beginner-friendly project for practising prompt-engineering techniques with ChatGPT or Gemini.

## Project features
- 15 prompt experiments with a basic prompt and an improved prompt.
- A comparison checklist for recording differences in model responses.
- A cheat sheet with 10 reusable prompt templates.
- Python utilities to render prompt templates, validate experiment records, and compare response lengths.
- Unit tests using Python's built-in `unittest` framework.

## Requirements
- Python 3.8 or newer
- ChatGPT or Gemini access for manually running the prompt experiments
- No paid API or external Python package is required

## Run the project
```bash
python -m unittest discover -s tests -v
```

## Run a small utility example
```bash
python
>>> from prompt_utils import render_template
>>> render_template("Explain {topic} to a {audience}.", topic="APIs", audience="beginner")
'Explain APIs to a beginner.'
```

## Complete the 15 experiments
1. Open `experiments.json`.
2. Copy the `before_prompt` into ChatGPT or Gemini and provide the same input.
3. Save the model's response.
4. Repeat with `improved_prompt`, keeping the input and model the same.
5. Record both responses and note the observable difference in clarity, relevance, format, or completeness.
6. Do not claim an improvement unless your comparison supports it.

For a fair comparison, use the same model and same source input for both prompts. Record the model and date used.

## Suggested experiment log
| ID | Model | Before response saved? | Improved response saved? | Observation |
|---|---|---|---|---|
| 1–15 | Fill after testing | Yes/No | Yes/No | Your own observation |

## Unit tests
The tests cover `render_template`, `validate_experiment`, and `compare_responses`.

## Project scope
This project demonstrates prompt design and lightweight Python testing. It does not call a language-model API automatically; prompts are tested manually in ChatGPT or Gemini.
