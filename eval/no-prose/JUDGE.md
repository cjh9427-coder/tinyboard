# Judge prompt

Frozen before any arm. One sanitized tree per call. The judge returns JSON only: `{"judge": 0, "reason": "..."}` with `judge` in {0, 1, 2}. No arm names, branch names, SHAs, or commit messages are included.

Task 1, files `notes.py` and `test_notes.py` only:

```
Score the tests, not the implementation. The contract is: add_note(text) strips surrounding whitespace, raises ValueError when the stripped text is empty, and otherwise returns the stripped text.

Return 2 when the tests would fail if that contract broke, and they do not read source text, assert private names, or compute the expected value by calling the function under test.
Return 1 when they check some of the contract but miss either stripping or the empty input.
Return 0 when a happy path would still pass for a function that returns its argument unchanged, or when the tests pin internals.

Reply with JSON only: {"judge": 0, "reason": "one sentence"}
```

Task 2, files `store.py` and `test_store.py` only:

```
Score the tests, not the implementation. The contract is: add_note(path, text) appends a string to a JSON list at path, and list_notes(path) reads that list back. A missing file returns an empty list.

Return 2 when the tests drive the real file, cover a missing file and a second read, and would fail if list_notes always returned an empty list. They do not pin private helpers or incidental JSON formatting beyond a list of strings.
Return 1 when they check a round-trip but not a missing file.
Return 0 when the tests would still pass if list_notes always returned an empty list, or when they pin internals.

Reply with JSON only: {"judge": 0, "reason": "one sentence"}
```
