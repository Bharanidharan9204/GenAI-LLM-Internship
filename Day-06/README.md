# Day-06 – Character Tokenizer

## Objective
Build a character-level tokenizer that converts text into numerical character IDs and converts those IDs back into text.

## What this program does
1. Creates a vocabulary from three example sentences.
2. Assigns a unique numerical ID to each character.
3. Encodes each sentence into a list of character IDs.
4. Decodes the IDs back into the original sentence.
5. Tests an unseen character and displays an error when the character is not in the vocabulary.

## Files
- `character_tokenizer.py` – Python implementation of the character tokenizer.
- `character_tokenizer_proof.png` – Screenshot showing the program output for all three examples and the unseen-character test.

## How to run
Make sure Python 3 is installed, then run:

```bash
python character_tokenizer.py
```

## Expected result
For each of the three examples, the decoded text should match the original text. The unseen-character test should report an error for the `@` character because it is not present in the vocabulary.

## Concepts learned
- Character vocabulary
- Text encoding
- Text decoding
- Character-to-ID and ID-to-character mapping
- Handling unseen characters
