![Free AWS practice questions for six certifications](assets/social-preview.png)

# Free AWS Certification Practice Exam Questions

120 original practice questions for six AWS certifications, each with an explanation of why the answer is right and the tempting options are wrong. Updated for 2027.

**[Start the interactive quiz](https://azizfaridf-lang.github.io/aws-practice-questions/)**. It runs in your browser, with no signup.

Original practice questions. No dumps. No shortcuts.

## Pick your exam

| Exam | Read | Practice | Review | Go longer |
| --- | --- | --- | --- | --- |
| **AWS Certified Cloud Practitioner** (CLF-C02) | [20 questions](questions/clf-c02.md) | [Start quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#clf-c02) | [CLF-C02 cheat sheet](https://cloudexampro.com/aws-clf-c02-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) | [Free CLF-C02 practice exam](https://cloudexampro.com/aws-certified-cloud-practitioner-clf-c02/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) |
| **AWS Certified AI Practitioner** (AIF-C01) | [20 questions](questions/aif-c01.md) | [Start quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#aif-c01) | [AIF-C01 cheat sheet](https://cloudexampro.com/aws-certified-ai-practitioner-aif-c01-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) | [Free AIF-C01 practice exam](https://cloudexampro.com/aws-certified-ai-practitioner-aif-c01-free-exam/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) |
| **AWS Certified Solutions Architect – Associate** (SAA-C03) | [20 questions](questions/saa-c03.md) | [Start quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#saa-c03) | [SAA-C03 cheat sheet](https://cloudexampro.com/aws-saa-c03-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) | [Free SAA-C03 practice exam](https://cloudexampro.com/aws-solutions-architect-associate-saa-c03/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) |
| **AWS Certified Developer – Associate** (DVA-C03) | [20 questions](questions/dva-c03.md) | [Start quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#dva-c03) | [DVA-C03 cheat sheet](https://cloudexampro.com/aws-dva-c03-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) | [Free DVA-C03 practice exam](https://cloudexampro.com/aws-certified-developer-associate-dva-c03-free-exam/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) |
| **AWS Certified CloudOps Engineer – Associate** (SOA-C03) | [20 questions](questions/soa-c03.md) | [Start quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#soa-c03) | [SOA-C03 cheat sheet](https://cloudexampro.com/aws-soa-c03-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) | [Free SOA-C03 practice exam](https://cloudexampro.com/aws-certified-cloudops-engineer-associate-soa-c03-free-exam/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) |
| **AWS Certified Data Engineer – Associate** (DEA-C01) | [20 questions](questions/dea-c01.md) | [Start quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#dea-c01) | [DEA-C01 cheat sheet](https://cloudexampro.com/aws-dea-c01-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) | [Free DEA-C01 practice exam](https://cloudexampro.com/aws-certified-data-engineer-associate-dea-c01-free-exam/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) |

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
- **[Flashcards](study/flashcards.csv)**: all 120 questions as an Anki import file.
- **[Four-week study plan](study/study-plan.md)**: a checklist you can copy into your own fork.
- **[Error log](study/error-log.md)**: find out why you miss questions, not just which ones.
- **[Question data](data/questions.json)**: clean JSON if you want to build your own tool.

## How to get the most from it

1. Answer before you open the solution. A guess you got right counts as a miss.
2. For every miss, name the clue in the question that decided it.
3. Wait two days, then try the missed questions again.
4. When you stop missing them, move to a full-length timed exam.

## Contributing

Corrections are very welcome, because AWS changes often. [Open an issue](https://github.com/azizfaridf-lang/aws-practice-questions/issues/new/choose) or read [CONTRIBUTING.md](CONTRIBUTING.md). Please never submit questions you remember from a real exam.

If this helped you, a star makes it easier for the next person to find.

## Who makes this

[CloudExamPro](https://cloudexampro.com/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo) maintains this repository. We also sell full-length practice exams. Everything in this repository is free, and you don't need an account to use it.

## License and disclaimer

Questions and study material: [CC BY-NC-SA 4.0](LICENSE.md). Code: MIT.

This project is independent. It is not affiliated with, endorsed by or sponsored by Amazon Web Services. AWS and related marks are trademarks of Amazon.com, Inc. or its affiliates. The questions are original and do not come from any AWS exam.
