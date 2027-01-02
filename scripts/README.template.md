![Free AWS practice questions for six certifications](assets/social-preview.png)

# Free AWS Certification Practice Exam Questions

{{TOTAL}} original practice questions for six AWS certifications, each with an explanation of why the answer is right and the tempting options are wrong. Updated for 2027.

**[Start the interactive quiz]({{QUIZ}})**. It runs in your browser, with no signup.

Original practice questions. No dumps. No shortcuts.

## Pick your exam

| Exam | Read | Practice | Review | Go longer |
| --- | --- | --- | --- | --- |
{{EXAM_TABLE}}

## Try one now

A stateless web application runs on one EC2 instance. It must keep serving users if an Availability Zone fails, without manual work. Which design fits?

- **A.** A larger instance in the same Availability Zone
- **B.** Two instances in one subnet behind a load balancer
- **C.** An Auto Scaling group across two Availability Zones behind a load balancer
- **D.** Nightly AMI backups to another Region

<details>
<summary>Show answer</summary>

**C. An Auto Scaling group across two Availability Zones behind a load balancer**

Healthy instances in the surviving zone keep serving traffic, and Auto Scaling replaces lost capacity. B is the trap: a subnet sits in one Availability Zone, so both instances share the same risk.

</details>

## What else is here

- **[AWS services closed to new customers](study/aws-service-changes.md)**: your notes may still teach them. Check this before you study.
- **[Service comparisons](study/service-comparisons.md)**: the one clue that separates look-alike services, such as SQS, SNS and EventBridge.
- **[SAA-C03 architecture drills](https://github.com/azizfaridf-lang/aws-saa-c03-architecture-drills)**: a separate five-minute exercise where one small change flips the right answer.
- **[Flashcards](study/flashcards.csv)**: all {{TOTAL}} questions as an Anki import file.
- **[Four-week study plan](study/study-plan.md)**: a checklist you can copy into your own fork.
- **[Error log](study/error-log.md)**: find out why you miss questions, not just which ones.
- **[Question data](data/questions.json)**: clean JSON if you want to build your own tool.

## How to get the most from it

1. Answer before you open the solution. A guess you got right counts as a miss.
2. For every miss, name the clue in the question that decided it.
3. Wait two days, then try the missed questions again.
4. When you stop missing them, move to a full-length timed exam.

## Contributing

Corrections are very welcome, because AWS changes often. [Open an issue]({{REPO}}/issues/new/choose) or read [CONTRIBUTING.md](CONTRIBUTING.md). Please never submit questions you remember from a real exam.

If this helped you, a star makes it easier for the next person to find.

## Who makes this

[CloudExamPro]({{SITE}}) maintains this repository. We also sell full-length practice exams. Everything in this repository is free, and you don't need an account to use it.

## License and disclaimer

Questions and study material: [CC BY-NC-SA 4.0](LICENSE.md). Code: MIT.

This project is independent. It is not affiliated with, endorsed by or sponsored by Amazon Web Services. AWS and related marks are trademarks of Amazon.com, Inc. or its affiliates. The questions are original and do not come from any AWS exam.
