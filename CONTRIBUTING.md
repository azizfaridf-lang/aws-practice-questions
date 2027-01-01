# Contributing

Thank you for helping. Corrections matter most, because AWS changes often.

## Report a mistake

Open an issue with the question ID (for example `saa-c03-07`), what is wrong, and a link to the AWS documentation that shows it.

## Suggest a question

1. Write it yourself. **Never submit a question you saw on a real exam.** That breaks the AWS Certification agreement, and we will close the pull request.
2. Test a decision, not a definition.
3. Use four choices. Each wrong answer should be believable.
4. Explain why the answer is right and why the closest wrong answer fails.
5. Link the AWS documentation in the pull request.

Edit only `data/questions.json`, then run:

```bash
python3 scripts/validate.py
python3 scripts/build.py
```

The build creates the question pages, the quiz data, the flashcards and the README. Don't edit those by hand.
