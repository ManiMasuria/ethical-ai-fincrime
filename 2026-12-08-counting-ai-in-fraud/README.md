# A counting rule for AI in fraud

Companion to the article [Fraud reports mentioning AI are up 395%. The number of frauds that used AI is still unknown.](https://www.linkedin.com/pulse/fraud-reports-mentioning-ai-up-395-number-frauds-used-manoj-masuria-rpa6e/) (LinkedIn, 08/12/2026).

## The point

A report that mentions AI is a count of what the victim noticed, not of what the criminal used. Until a firm writes down a definition and adds a field, nobody in it can say how much of its fraud is AI enabled, and no vendor control bought against that risk can be measured.

There are three ways to count:

1. **Self report.** The victim says the word.
2. **Analyst coding.** Someone reads the case and applies a label against a written definition.
3. **Forensic attribution.** Someone examines the artefact (the voice, the video, the document) and establishes how it was made.

They produce three different numbers. Most published figures are the first kind.

## What is in this folder

| File | Use |
|---|---|
| [`case-field-definition.md`](case-field-definition.md) | The definition, the field, the evidence grade and the reporting rule, ready to adapt into a fraud case system and MI pack |
| [`ai_fraud_counting.py`](ai_fraud_counting.py) | Runnable example: the naive count from the article against a defined, graded count on the same cases |
| [`sources.md`](sources.md) | Primary sources behind the article, as checked on 07/12/2026 |

Run the example with Python 3.9 or later, no dependencies:

```
python ai_fraud_counting.py
```

## Six things to do before the board asks

1. Write the definition: three tiers plus *unknown*, and *unknown* is allowed.
2. Add the field: one field in the case system, one fixed key term in the SAR narrative.
3. Re-code last quarter by hand: 100 closed cases against the definition. That is your baseline.
4. Grade the evidence when you report it: "victim reported" and "forensically attributed" are different sentences.
5. Bring the AI used *against* you inside the AI governance scope.
6. Respond to the FCA's CP26/38 on the Financial Crime Guide (closes 24/12/2026) and ask that it say how firms should record AI enabled fraud.

*Not legal or regulatory advice.*
