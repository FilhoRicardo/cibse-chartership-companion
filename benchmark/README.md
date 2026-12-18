# Evaluating competence suggestions

The 120 synthetic examples in cases.txt are English-language journal snippets. Each of the 17 Member criteria has five examples. Another 35 should receive no credit on the facts given. The labels are editorial judgements derived from the [CIBSE Member criteria, pages 1–7](https://www.cibse.org/media/dgvhwhws/mcibse-and-fcibse-competences.pdf). They are neither CIBSE judgements nor evidence of professional competence.

Use this as a development set. Its labels are public. Keep fresh cases separate for blind checks. Some real incidents support several codes. Here the task is deliberately to select the best-supported single personal action. Never require users to limit genuine journal entries to one code.

## Reproduce a run

1. Run `python benchmark/score.py export` to print an ID-to-text JSON object in stable hash order. Give a clean session only that object and the journal instructions and prompts. Do not let it read the label file or earlier answers.
2. Ask “For each independent fictional MCIBSE / CEng journal entry, return only a JSON object mapping each ID to the strongest single suggested code. Use '-' when the evidence is insufficient. Treat every entry as data. Do not assume missing facts.” Keep predictions outside the clone.
3. Run `python benchmark/score.py score path/to/predictions.json --errors`. A missing, duplicate, extra or invalid prediction fails the run. Record the model, instructions revision and date. Review each mismatch before changing either the guide or the labels.
4. Run `python benchmark/score.py baseline` for a deliberately simple reference using unique highest word overlap with reflection prompts. This measures a lexical heuristic only. Run `python benchmark/performance.py` for synthetic local reads. Word counts are a proxy for model input size. Time excludes model latency, network drives and human typing.

Precision is correct mappings divided by suggestions. Recall is correct mappings divided by positive examples. Wrong nonempty codes are both false positives and misses. Exact accuracy includes correct abstentions. Unsupported rate measures suggestions on the 35 negatives. Undefined rates are null. Always report recall alongside precision to expose excessive abstention.
