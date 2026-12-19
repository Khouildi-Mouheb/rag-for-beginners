# Build Your Own RAG System (Python, beginner)

Chat with your own documents in the terminal. Under 50 lines of Python, one free API key.

This is the code from the [MouhebDev](https://www.youtube.com/@mouhebDev) video **"Build a FREE RAG System for Beginners"**.

```
Ready ! 2 docs , 6 chunks

You: how long does the robot battery last ?
AI : The battery lasts up to 150 minutes in normal mode and 90 minutes in turbo mode.

You: who is the ceo of the company ?
AI : I don't know
```

## How it works

| Step | What happens | Function |
|------|--------------|----------|
| 1 | Load every `.txt` file in `docs/` | `load_docs()` |
| 2 | Cut each text into chunks of 60 words, 15 shared with the next one | `chunk()` |
| 3 | Turn each chunk into an embedding (a vector of numbers) | Chroma does it |
| 4 | Store the chunks and their vectors in a vector database | `build_db()` |
| 5 | Find the 3 chunks closest to the question | `retrieve()` |
| 6 | Send those chunks + the question to the LLM | `answer()` |

The prompt tells the model to answer **only** from the context, and to say "I don't know" otherwise.

Stack: Python, [ChromaDB](https://www.trychroma.com/) (vector database + a small local embedding model), [Groq](https://console.groq.com/) (model `openai/gpt-oss-120b`).

## Setup

1. Python 3.10 or newer.
2. (Optional) a virtual environment:
   ```bash
   python3 -m venv env
   source env/bin/activate        # Windows: env\Scripts\activate
   ```
3. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```
   `tokenizers` is pinned to 0.23.3: version 1.0 removed a function that Chroma still uses.
4. Get a free API key at [console.groq.com](https://console.groq.com/) (API Keys, Create API Key).
5. Copy `.env.example` to `.env` and put your key in it:
   ```
   GROQ_API_KEY=your-key-here
   ```
   Never share `.env` or push it to GitHub (it's already in `.gitignore`).

## Run

```bash
python3 rag.py
```

Type a question, or `exit` to quit. The first run downloads Chroma's small embedding model (about 80 MB), only once.

## Use your own documents

Put any `.txt` files in the `docs/` folder: your notes, a course, your company docs.

## Common errors

- `The api_key client option must be set`: your `.env` is missing or misnamed, or `load_dotenv()` comes after `Groq()` in the code. It must come first.
- `'tokenizers.Tokenizer' object has no attribute 'enable_truncation'`: run `pip install "tokenizers==0.23.3"`.

## Next

Part 2: turn this into a real API with FastAPI. Subscribe to [MouhebDev on YouTube](https://www.youtube.com/@mouhebDev) so you don't miss it.