# AWS Certified Solutions Architect – Associate Practice Questions (SAA-C03)

20 original SAA-C03 questions with explanations. Pick an answer before you open the solution.

[Take these as an interactive quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#saa-c03) · [Official exam guide](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html) · [All exams](../README.md)

| Exam fact | Value |
| --- | --- |
| Questions | 65 (50 scored, 15 unscored) |
| Time | 130 minutes |
| Passing score | 720 on a scale of 100–1,000 |

## Domain 1: Design Secure Architectures (30%)

### 1. Secrets rotation

An application stores an Amazon RDS password in a configuration file. The password must now be encrypted and rotated automatically with the least custom code. What should the architect recommend?

- **A.** An EC2 user data script
- **B.** AWS Secrets Manager with automatic rotation
- **C.** An encrypted object in Amazon S3
- **D.** An environment variable encrypted with AWS KMS

<details>
<summary>Show answer</summary>

**B. AWS Secrets Manager with automatic rotation**

Secrets Manager encrypts secrets and supports built-in rotation for RDS. The other options might protect the value at rest, but you would have to build rotation yourself.

</details>

### 2. Private access to S3

EC2 instances in private subnets must read from Amazon S3 without using the internet. The solution should have no hourly charge. What should be added?

- **A.** An interface VPC endpoint for S3
- **B.** A NAT gateway
- **C.** A gateway VPC endpoint for S3
- **D.** An internet gateway

<details>
<summary>Show answer</summary>

**C. A gateway VPC endpoint for S3**

A gateway endpoint routes S3 traffic privately and has no hourly or data processing charge. An interface endpoint also works privately but is billed hourly, and a NAT gateway is billed too.

</details>

### 3. Cross-account access

A third-party monitoring vendor needs read access to resources in a customer's AWS account. What is the most secure approach?

- **A.** An IAM role the vendor assumes, with an external ID
- **B.** A public S3 bucket with exported data
- **C.** The root user with MFA
- **D.** An IAM user with access keys sent by email

<details>
<summary>Show answer</summary>

**A. An IAM role the vendor assumes, with an external ID**

A cross-account role gives temporary credentials, and the external ID helps prevent the confused deputy problem.

</details>

### 4. Organization guardrails

A company must stop every account in an organizational unit from using Regions outside Europe, even for account administrators. What should it use?

- **A.** An IAM permissions boundary in one account
- **B.** An AWS Budgets action
- **C.** A service control policy
- **D.** A security group rule

<details>
<summary>Show answer</summary>

**C. A service control policy**

SCPs set the maximum permissions for member accounts in AWS Organizations, including their administrators. They don't grant permissions, and they don't affect the management account.

</details>

### 5. Web protection

A public Application Load Balancer is receiving SQL injection attempts. Which service should filter these requests?

- **A.** Network ACLs
- **B.** AWS Shield Standard
- **C.** AWS WAF
- **D.** Amazon Inspector

<details>
<summary>Show answer</summary>

**C. AWS WAF**

WAF inspects HTTP requests and has managed rules for SQL injection. Shield Standard covers common network and transport layer DDoS attacks, and network ACLs can't read HTTP content.

</details>

### 6. S3 origin protection

Objects in a private S3 bucket must be reachable only through one CloudFront distribution. What should be configured?

- **A.** A public bucket policy with a Referer condition
- **B.** Origin access control and a matching bucket policy
- **C.** S3 Transfer Acceleration
- **D.** S3 static website hosting

<details>
<summary>Show answer</summary>

**B. Origin access control and a matching bucket policy**

Origin access control signs CloudFront's requests, and the bucket policy allows only that distribution. A Referer header can be forged.

</details>

## Domain 2: Design Resilient Architectures (26%)

### 7. Surviving a zone failure

A stateless web application runs on one EC2 instance. It must keep serving users if an Availability Zone fails, without manual work. Which design fits?

- **A.** Two instances in one subnet behind a load balancer
- **B.** An Auto Scaling group across two Availability Zones behind a load balancer
- **C.** Nightly AMI backups to another Region
- **D.** A larger instance in the same Availability Zone

<details>
<summary>Show answer</summary>

**B. An Auto Scaling group across two Availability Zones behind a load balancer**

Healthy instances in the surviving zone keep serving traffic, and Auto Scaling replaces lost capacity. A subnet sits in one Availability Zone, so two instances in one subnet share the same risk.

</details>

### 8. RDS availability

A production RDS for PostgreSQL database needs automatic failover to another Availability Zone. What should be enabled?

- **A.** Automated backups with 35-day retention
- **B.** Storage autoscaling
- **C.** A read replica in the same zone
- **D.** A Multi-AZ deployment

<details>
<summary>Show answer</summary>

**D. A Multi-AZ deployment**

Multi-AZ keeps a synchronous standby and fails over automatically. Read replicas are mainly for read scaling, and backups need a restore.

</details>

### 9. Poison messages

One malformed message in an SQS queue keeps failing and returning to the queue. How can the team isolate it for inspection?

- **A.** Configure a dead-letter queue with a maximum receive count
- **B.** Switch the queue to FIFO
- **C.** Increase the message retention period
- **D.** Turn on long polling

<details>
<summary>Show answer</summary>

**A. Configure a dead-letter queue with a maximum receive count**

After the maximum number of receives, SQS moves the message to the dead-letter queue. Long polling only reduces empty responses.

</details>

### 10. Fan-out

Each new order must reach billing, shipping and analytics, and each system must keep its own copy if it is offline. Which design fits?

- **A.** One Lambda function that calls each system in turn
- **B.** An SNS topic with one SQS queue per system
- **C.** An SNS topic with three email subscriptions
- **D.** One SQS queue shared by all three systems

<details>
<summary>Show answer</summary>

**B. An SNS topic with one SQS queue per system**

SNS sends a copy to each queue, and each queue buffers for its own system. Consumers of one shared queue compete for messages, so each message is normally handled by only one of them.

</details>

### 11. Disaster recovery

A company needs a scaled-down but working copy of its application always running in a second Region, ready to scale up. Which strategy is this?

- **A.** Backup and restore
- **B.** Multi-site active/active
- **C.** Warm standby
- **D.** Pilot light

<details>
<summary>Show answer</summary>

**C. Warm standby**

Warm standby runs a smaller, functional copy. In pilot light, core data is live but the application servers are not serving until you start them. Active/active serves full traffic from both Regions.

</details>

## Domain 3: Design High-Performing Architectures (24%)

### 12. Hot reads

Product pages request the same few rows from an RDS database thousands of times a minute. Data may be a few seconds old. What gives the fastest reads?

- **A.** Amazon ElastiCache in front of the database
- **B.** A Multi-AZ standby
- **C.** Amazon SQS in front of the database
- **D.** A larger backup window

<details>
<summary>Show answer</summary>

**A. Amazon ElastiCache in front of the database**

An in-memory cache serves hot data quickly and takes those reads off the database. In a Multi-AZ DB instance deployment, the single standby does not serve reads.

</details>

### 13. Global UDP traffic

A multiplayer game uses UDP and needs static IP addresses that route players to the nearest healthy Region. Which service fits?

- **A.** An Application Load Balancer
- **B.** AWS Global Accelerator
- **C.** Amazon API Gateway
- **D.** Amazon CloudFront

<details>
<summary>Show answer</summary>

**B. AWS Global Accelerator**

Global Accelerator provides static anycast IPs and supports TCP and UDP. CloudFront and Application Load Balancers work with HTTP-based traffic.

</details>

### 14. Key-value at scale

A shopping cart service needs single-digit millisecond reads and writes at any scale, with lookups by customer ID. Which database fits best?

- **A.** Amazon DynamoDB
- **B.** Amazon Athena
- **C.** Amazon Redshift
- **D.** Amazon Neptune

<details>
<summary>Show answer</summary>

**A. Amazon DynamoDB**

DynamoDB is built for key-value access with consistent low latency. Redshift and Athena are for analytics, and Neptune is a graph database.

</details>

### 15. HPC storage

A Linux compute cluster needs a parallel file system with very high throughput that can work with data in S3. Which service fits?

- **A.** AWS Storage Gateway
- **B.** Amazon EFS One Zone
- **C.** Amazon EBS Cold HDD
- **D.** Amazon FSx for Lustre

<details>
<summary>Show answer</summary>

**D. Amazon FSx for Lustre**

FSx for Lustre is a parallel file system for high-performance computing and can be linked to S3.

</details>

### 16. Lambda and RDS

Bursts of Lambda invocations open so many short connections that an RDS database runs out of them. What should be added?

- **A.** A NAT gateway
- **B.** A larger Lambda memory setting
- **C.** Amazon RDS Proxy
- **D.** An S3 event notification

<details>
<summary>Show answer</summary>

**C. Amazon RDS Proxy**

RDS Proxy pools and shares database connections. More memory makes each function faster, but doesn't limit the number of connections.

</details>

## Domain 4: Design Cost-Optimized Architectures (20%)

### 17. S3 lifecycle

Reports in S3 Standard are read often for 30 days, then about once a quarter. They must always open immediately. What lowers cost?

- **A.** A lifecycle rule that moves them to S3 Standard-IA after 30 days
- **B.** Turning on S3 Versioning
- **C.** A lifecycle rule that moves them to S3 Glacier Deep Archive after 30 days
- **D.** Copying them to an EBS volume

<details>
<summary>Show answer</summary>

**A. A lifecycle rule that moves them to S3 Standard-IA after 30 days**

Standard-IA has a lower storage price and still gives millisecond access. Deep Archive is cheaper to store, but a restore takes hours.

</details>

### 18. NAT gateway cost

Private instances download several terabytes a day from S3 in the same Region through a NAT gateway. How can the team cut that cost?

- **A.** Move the instances to another Region
- **B.** Add a second NAT gateway
- **C.** Replace S3 with Amazon EBS snapshots
- **D.** Send S3 traffic through a gateway VPC endpoint

<details>
<summary>Show answer</summary>

**D. Send S3 traffic through a gateway VPC endpoint**

A gateway endpoint removes the NAT data processing charge for S3 traffic. A second NAT gateway adds another hourly charge.

</details>

### 19. Flexible commitment

A company runs steady compute for the next year, but expects to change instance families and move some work to Fargate. Which option gives a discount with the most flexibility?

- **A.** An EC2 Instance Savings Plan
- **B.** A Capacity Reservation
- **C.** A Standard Reserved Instance
- **D.** A Compute Savings Plan

<details>
<summary>Show answer</summary>

**D. A Compute Savings Plan**

Compute Savings Plans apply across instance families and Regions, and to Fargate and Lambda. EC2 Instance Savings Plans are tied to one family in one Region.

</details>

### 20. Unpredictable access

Large objects in S3 move between frequent and rare access with no clear pattern. The team doesn't want to manage tiers. Which storage class fits?

- **A.** S3 Standard
- **B.** S3 Glacier Flexible Retrieval
- **C.** S3 One Zone-IA
- **D.** S3 Intelligent-Tiering

<details>
<summary>Show answer</summary>

**D. S3 Intelligent-Tiering**

Intelligent-Tiering moves objects between access tiers automatically based on usage, for a small monitoring charge per object.

</details>

---

## Keep going

- [Free AWS Solutions Architect – Associate practice exam (SAA-C03): 25 more questions, timed, no signup](https://cloudexampro.com/aws-solutions-architect-associate-saa-c03/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Solutions Architect – Associate cheat sheet (SAA-C03)](https://cloudexampro.com/aws-saa-c03-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Solutions Architect – Associate study guide (SAA-C03)](https://cloudexampro.com/aws-solutions-architect-saa-c03-guide/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [Service comparisons](../study/service-comparisons.md)

Found a mistake? [Open an issue](https://github.com/azizfaridf-lang/aws-practice-questions/issues/new/choose).
