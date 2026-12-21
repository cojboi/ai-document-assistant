# Document evidence assistant

Search a UTF-8 text file and receive numbered excerpts. An optional local Ollama model can select the most relevant passages. The application always prints text from the original file.

## Run without a model

Python 3.11+ and the standard library are sufficient.

```sh
printf 'Support opens at nine.\nTravel receipts are due Friday.\n' > sample.txt
python3 assistant.py sample.txt 'When are travel receipts due?'
python3 -m unittest -v
```

Expected evidence: **[L2] Travel receipts are due Friday.**

## Optional local AI

Start Ollama with an installed model. Replace the example model name if necessary.

```sh
python3 assistant.py sample.txt 'When are travel receipts due?' --model llama3.2
```

The CLI sends the question and up to four matches to the local loopback endpoint. Use a locally running model and fictional text. The model selects line IDs only. Unknown IDs and transport failures trigger a labelled keyword fallback. An empty selection is an abstention.

## Trade-offs

The retriever ranks distinct overlapping terms by inverse document frequency with a length penalty. Preserve one meaningful sentence per line. Paraphrases without shared terms may be missed. Valid line IDs preserve citation fidelity but cannot guarantee relevance.

[Source](assistant.py) · [Offline tests](test_assistant.py)

The tests simulate model replies, missing evidence, timeouts and malformed references. They do not benchmark an installed model.
