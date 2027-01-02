# AWS Certified Cloud Practitioner Practice Questions (CLF-C02)

20 original CLF-C02 questions with explanations. Pick an answer before you open the solution.

[Take these as an interactive quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#clf-c02) · [Official exam guide](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html) · [All exams](../README.md)

| Exam fact | Value |
| --- | --- |
| Questions | 65 (50 scored, 15 unscored) |
| Time | 90 minutes |
| Passing score | 700 on a scale of 100–1,000 |

## Domain 1: Cloud Concepts (24%)

### 1. Elasticity

A tax-filing website is very busy in April and quiet for the rest of the year. The company wants to run more servers in April and stop paying for them in May. Which cloud benefit does this describe?

- **A.** Loose coupling
- **B.** Elasticity
- **C.** High durability
- **D.** Data sovereignty

<details>
<summary>Show answer</summary>

**B. Elasticity**

Elasticity is the ability to add and remove capacity as demand changes, so you pay for the peak only while it lasts. Durability is about not losing data, and loose coupling is about components that don't depend directly on each other.

</details>

### 2. Economies of scale

Why can AWS often offer a lower pay-as-you-go price than a company could achieve by buying its own hardware?

- **A.** AWS shares one operating system between customers
- **B.** AWS combines the usage of many customers
- **C.** AWS requires long contracts from every customer
- **D.** AWS turns off customer servers at night

<details>
<summary>Show answer</summary>

**B. AWS combines the usage of many customers**

Aggregated usage across many customers gives AWS economies of scale, which lowers the unit cost. Pay-as-you-go pricing does not require a long contract.

</details>

### 3. CapEx vs OpEx

A company replaces a large upfront server purchase with a monthly AWS bill based on what it used. How has its spending changed?

- **A.** From operating expense to fixed asset
- **B.** From variable expense to capital expense
- **C.** From capital expense to variable expense
- **D.** From indirect cost to sunk cost

<details>
<summary>Show answer</summary>

**C. From capital expense to variable expense**

Buying servers is a capital expense. Paying for consumption is a variable (operating) expense that follows usage.

</details>

### 4. Well-Architected Framework

A team wants its workload to recover automatically from failure and keep working as expected. Which Well-Architected pillar covers this goal most directly?

- **A.** Cost optimization
- **B.** Sustainability
- **C.** Performance efficiency
- **D.** Reliability

<details>
<summary>Show answer</summary>

**D. Reliability**

Reliability is about a workload performing its function correctly and recovering from failure. Performance efficiency is about using resources well as demand and technology change.

</details>

### 5. Migration strategies

A company moves an application to EC2 without changing its code or architecture. Which migration strategy is this?

- **A.** Rehost
- **B.** Repurchase
- **C.** Retire
- **D.** Refactor

<details>
<summary>Show answer</summary>

**A. Rehost**

Rehosting is 'lift and shift'. Refactoring redesigns the application, repurchasing moves to a different product (often SaaS), and retiring switches it off.

</details>

## Domain 2: Security and Compliance (30%)

### 6. Shared responsibility: EC2

Who installs security patches on the guest operating system of a customer's EC2 instance?

- **A.** AWS
- **B.** The hardware manufacturer
- **C.** AWS Support, on request
- **D.** The customer

<details>
<summary>Show answer</summary>

**D. The customer**

On EC2, AWS secures the facilities, hardware and virtualization layer. The customer manages the guest operating system and everything installed on it.

</details>

### 7. Shared responsibility: managed services

A company moves a database from EC2 to Amazon RDS. Which task moves to AWS?

- **A.** Choosing which VPC security groups to attach
- **B.** Deciding which users can query each table
- **C.** Classifying the data stored in the tables
- **D.** Patching the database host operating system

<details>
<summary>Show answer</summary>

**D. Patching the database host operating system**

RDS is a managed service, so AWS handles the host operating system. Access to data, data classification and network access rules stay with the customer.

</details>

### 8. IAM roles

An application on EC2 needs to read objects from Amazon S3. What is the most secure way to give it access?

- **A.** Store access keys in the application code
- **B.** Make the S3 bucket public
- **C.** Attach an IAM role to the instance
- **D.** Share the root user password with the application

<details>
<summary>Show answer</summary>

**C. Attach an IAM role to the instance**

A role gives the instance temporary credentials that rotate automatically. Long-term keys in code can leak, and public buckets expose the data to everyone.

</details>

### 9. Root user

Which action should a company take first to protect the root user of a new AWS account?

- **A.** Create root access keys for the administrators
- **B.** Use the root user for daily work
- **C.** Turn on multi-factor authentication
- **D.** Share the root password in a team vault for all staff

<details>
<summary>Show answer</summary>

**C. Turn on multi-factor authentication**

AWS recommends MFA on the root user, no root access keys, and using the root user only for tasks that require it.

</details>

### 10. Audit history

An IAM role was deleted yesterday. Which service shows who made the API call?

- **A.** AWS CloudTrail
- **B.** Amazon Inspector
- **C.** Amazon CloudWatch
- **D.** AWS Trusted Advisor

<details>
<summary>Show answer</summary>

**A. AWS CloudTrail**

CloudTrail records API activity: who did what, when and from where. CloudWatch is for metrics, logs and alarms. Inspector looks for software vulnerabilities.

</details>

### 11. Compliance reports

An auditor asks for AWS SOC reports. Where can the company download them?

- **A.** Amazon GuardDuty
- **B.** AWS Config
- **C.** AWS Security Hub
- **D.** AWS Artifact

<details>
<summary>Show answer</summary>

**D. AWS Artifact**

AWS Artifact gives on-demand access to AWS compliance reports. AWS Config checks your own resources, and Security Hub collects your security findings.

</details>

## Domain 3: Cloud Technology and Services (34%)

### 12. Object storage

A company needs to store millions of images and retrieve each one by a unique key over HTTPS. Which service fits best?

- **A.** Amazon EBS
- **B.** Amazon S3
- **C.** Amazon EFS
- **D.** AWS Storage Gateway

<details>
<summary>Show answer</summary>

**B. Amazon S3**

S3 is object storage: each object is retrieved by its key. EBS is block storage for EC2, and EFS is a shared file system.

</details>

### 13. Serverless compute

A developer wants to run a short function whenever a file is uploaded, without managing servers. Which service fits?

- **A.** AWS Lambda
- **B.** Amazon EC2
- **C.** Amazon Lightsail
- **D.** AWS Outposts

<details>
<summary>Show answer</summary>

**A. AWS Lambda**

Lambda runs code in response to events and you don't manage any servers. EC2 and Lightsail both involve virtual servers.

</details>

### 14. Regions and Availability Zones

Which statement about AWS global infrastructure is correct?

- **A.** A Region contains multiple, physically separate Availability Zones
- **B.** Each Region has exactly one data center
- **C.** An Availability Zone contains multiple Regions
- **D.** Edge locations replace Regions for running EC2

<details>
<summary>Show answer</summary>

**A. A Region contains multiple, physically separate Availability Zones**

A Region is a geographic area with multiple isolated Availability Zones. Each zone has one or more data centers.

</details>

### 15. Content delivery

Users around the world complain that images load slowly from one S3 bucket. Which service caches the images closer to them?

- **A.** Amazon VPC
- **B.** AWS Direct Connect
- **C.** Amazon Route 53
- **D.** Amazon CloudFront

<details>
<summary>Show answer</summary>

**D. Amazon CloudFront**

CloudFront is a content delivery network that caches content at edge locations. Route 53 is DNS, and Direct Connect is a dedicated network link to AWS.

</details>

### 16. Message queues

Orders arrive faster than a worker application can process them. Which service can hold the orders until the workers are ready?

- **A.** Amazon SQS
- **B.** Amazon CloudWatch
- **C.** AWS Config
- **D.** Amazon SNS

<details>
<summary>Show answer</summary>

**A. Amazon SQS**

SQS is a queue: messages wait until a consumer processes them. SNS pushes messages to subscribers right away.

</details>

### 17. Infrastructure as code

A team wants to define its environment in a template and create the same stack in test and production. Which service should it use?

- **A.** Amazon EventBridge
- **B.** AWS Systems Manager Session Manager
- **C.** AWS CloudFormation
- **D.** AWS CloudTrail

<details>
<summary>Show answer</summary>

**C. AWS CloudFormation**

CloudFormation creates and updates resources from a template, which makes environments repeatable.

</details>

### 18. Managed relational database

A company wants a MySQL database with automated backups and patching handled by AWS. Which service fits?

- **A.** Amazon ElastiCache
- **B.** Amazon RDS
- **C.** Amazon DynamoDB
- **D.** Amazon Redshift

<details>
<summary>Show answer</summary>

**B. Amazon RDS**

RDS is managed relational database hosting and supports MySQL. DynamoDB is NoSQL, Redshift is a data warehouse, and ElastiCache is an in-memory cache.

</details>

## Domain 4: Billing, Pricing, and Support (12%)

### 19. Budget alerts

A finance team wants an email when monthly AWS spending is forecast to pass $5,000. Which tool should it use?

- **A.** AWS Pricing Calculator
- **B.** AWS Cost and Usage Reports
- **C.** AWS Budgets
- **D.** AWS Compute Optimizer

<details>
<summary>Show answer</summary>

**C. AWS Budgets**

AWS Budgets sends alerts on actual or forecast spend. Pricing Calculator estimates the cost of something you haven't built yet.

</details>

### 20. EC2 purchase options

A batch job can stop at any time and resume later. Which EC2 purchase option usually gives the lowest price?

- **A.** Dedicated Hosts
- **B.** Spot Instances
- **C.** On-Demand Instances
- **D.** On-Demand Capacity Reservations

<details>
<summary>Show answer</summary>

**B. Spot Instances**

Spot uses spare capacity at a large discount, and AWS can reclaim it. That suits work that can be interrupted. A Capacity Reservation holds capacity but gives no discount by itself.

</details>

---

## Keep going

- [Free AWS Cloud Practitioner practice exam (CLF-C02): 25 more questions, timed, no signup](https://cloudexampro.com/aws-certified-cloud-practitioner-clf-c02/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Cloud Practitioner cheat sheet (CLF-C02)](https://cloudexampro.com/aws-clf-c02-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Cloud Practitioner study guide (CLF-C02)](https://cloudexampro.com/clf-c02-study-guide/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [Service comparisons](../study/service-comparisons.md)

Found a mistake? [Open an issue](https://github.com/azizfaridf-lang/aws-practice-questions/issues/new/choose).
