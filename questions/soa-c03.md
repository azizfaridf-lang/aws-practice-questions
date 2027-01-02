# AWS Certified CloudOps Engineer – Associate Practice Questions (SOA-C03)

20 original SOA-C03 questions with explanations. Pick an answer before you open the solution.

[Take these as an interactive quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#soa-c03) · [Official exam guide](https://docs.aws.amazon.com/aws-certification/latest/sysops-administrator-associate-03/sysops-administrator-associate-03.html) · [All exams](../README.md)

| Exam fact | Value |
| --- | --- |
| Questions | 65 (50 scored, 15 unscored) |
| Time | 130 minutes |
| Passing score | 720 on a scale of 100–1,000 |

## Domain 1: Monitoring, Logging, Analysis, Remediation, and Performance Optimization (22%)

### 1. Memory metrics

A CloudOps engineer needs an alarm on memory use for EC2 instances, but no memory metric appears in CloudWatch. What should be done?

- **A.** Install and configure the CloudWatch agent
- **B.** Turn on VPC Flow Logs
- **C.** Change the instance tenancy
- **D.** Turn on detailed monitoring

<details>
<summary>Show answer</summary>

**A. Install and configure the CloudWatch agent**

EC2 doesn't send guest memory metrics by default, so the agent has to collect them. Detailed monitoring only makes the standard metrics more frequent.

</details>

### 2. Alarm noise

An operations team wants a page only when both CPU and error-rate alarms are in the ALARM state. What should it create?

- **A.** A composite alarm
- **B.** A CloudWatch dashboard
- **C.** A metric filter
- **D.** Two SNS topics

<details>
<summary>Show answer</summary>

**A. A composite alarm**

A composite alarm combines the states of other alarms with a rule such as AND, which cuts noise.

</details>

### 3. EBS bottleneck

A gp3 volume has high latency, and its IOPS sit at the configured limit. What is the most direct fix?

- **A.** Move the instance to another subnet
- **B.** Reboot the instance every night
- **C.** Increase the provisioned IOPS on the volume
- **D.** Take more snapshots

<details>
<summary>Show answer</summary>

**C. Increase the provisioned IOPS on the volume**

gp3 lets you raise IOPS and throughput separately from size. Check that the instance type's EBS limits aren't the real bottleneck.

</details>

### 4. Automated remediation

An EC2 status check alarm fires when the underlying host has a problem. The same instance should move to healthy hardware automatically. Which alarm action fits?

- **A.** Create an AMI
- **B.** Terminate the instance
- **C.** Send an email only
- **D.** Recover the instance

<details>
<summary>Show answer</summary>

**D. Recover the instance**

The EC2 recover action moves a supported instance to new hardware and keeps its ID, private IP addresses and EBS volumes. It is for system status check failures.

</details>

## Domain 2: Reliability and Business Continuity (22%)

### 5. Point-in-time recovery

A bad script deleted rows from an RDS database at 14:05. How can the team get back to 14:04?

- **A.** Reboot the database
- **B.** Restore to a point in time as a new DB instance
- **C.** Fail over to the Multi-AZ standby
- **D.** Promote a read replica created at 15:00

<details>
<summary>Show answer</summary>

**B. Restore to a point in time as a new DB instance**

Point-in-time recovery uses backups and transaction logs to create a new DB instance. The standby is a synchronous copy, so it has the deletion too.

</details>

### 6. Auto Scaling health

Instances in an Auto Scaling group fail the load balancer's health check but are never replaced. What is the most likely cause?

- **A.** The load balancer has access logs turned on
- **B.** The instances use gp3 volumes
- **C.** The group uses only EC2 health checks
- **D.** The group spans two Availability Zones

<details>
<summary>Show answer</summary>

**C. The group uses only EC2 health checks**

By default the group uses EC2 status checks. Turn on Elastic Load Balancing health checks so it also replaces instances that fail those.

</details>

### 7. Central backups

A company wants one place to schedule, retain and report on backups for EBS, RDS and EFS across accounts. Which service fits?

- **A.** Amazon Data Lifecycle Manager
- **B.** AWS Backup
- **C.** Amazon S3 Replication
- **D.** AWS DataSync

<details>
<summary>Show answer</summary>

**B. AWS Backup**

AWS Backup manages policies across many services and can work with AWS Organizations. Data Lifecycle Manager covers EBS snapshots and EBS-backed AMIs.

</details>

### 8. DNS failover

Traffic should go to a backup site only when the primary fails its health check. Which Route 53 routing policy fits?

- **A.** Geolocation
- **B.** Failover
- **C.** Weighted
- **D.** Latency

<details>
<summary>Show answer</summary>

**B. Failover**

Failover routing sends traffic to the secondary record when the primary is unhealthy.

</details>

### 9. Scheduled demand

A reporting application is always busy from 08:00 to 10:00 on weekdays and slow to start. Which scaling approach fits best?

- **A.** Turning off scale-out
- **B.** Simple scaling on disk space
- **C.** Manual scaling after complaints
- **D.** Scheduled scaling before 08:00

<details>
<summary>Show answer</summary>

**D. Scheduled scaling before 08:00**

When demand follows a known timetable, scheduled scaling adds capacity before it is needed.

</details>

## Domain 3: Deployment, Provisioning, and Automation (22%)

### 10. Drift

Someone changed a security group by hand that was created by CloudFormation. How can the team see the difference from the template?

- **A.** Run drift detection on the stack
- **B.** Read the Trusted Advisor report
- **C.** Delete and recreate the stack
- **D.** Create a change set with no edits

<details>
<summary>Show answer</summary>

**A. Run drift detection on the stack**

Drift detection compares the actual configuration of supported resources with the configuration in the stack.

</details>

### 11. Patching at scale

Hundreds of EC2 instances need approved OS patches installed during a weekly window. Which capability fits?

- **A.** Amazon Inspector scans with a weekly EventBridge rule
- **B.** EC2 Instance Connect
- **C.** AWS Config recorder
- **D.** Systems Manager Patch Manager with a maintenance window

<details>
<summary>Show answer</summary>

**D. Systems Manager Patch Manager with a maintenance window**

Patch Manager installs patches using a baseline, and a maintenance window controls the time. Inspector finds vulnerabilities but doesn't install patches.

</details>

### 12. Multi-account deployment

The same CloudFormation template must be deployed to 40 accounts and three Regions. What should be used?

- **A.** AWS RAM
- **B.** A Lambda layer
- **C.** CloudFormation StackSets
- **D.** Nested stacks

<details>
<summary>Show answer</summary>

**C. CloudFormation StackSets**

StackSets deploy and manage stacks across accounts and Regions. Nested stacks split one template into parts in the same account and Region.

</details>

### 13. Golden images

A team builds hardened AMIs by hand each month. Which service automates building, testing and distributing them?

- **A.** Amazon ECR
- **B.** AWS Elastic Beanstalk
- **C.** EC2 Image Builder
- **D.** AWS CodeArtifact

<details>
<summary>Show answer</summary>

**C. EC2 Image Builder**

EC2 Image Builder runs image pipelines on a schedule. ECR stores container images.

</details>

## Domain 4: Security and Compliance (16%)

### 14. Access denied

An IAM user has an Allow for s3:GetObject, but a bucket policy has an explicit Deny for that user. What happens?

- **A.** The result depends on which policy is newer
- **B.** The request is allowed
- **C.** The user is asked for MFA
- **D.** The request is denied

<details>
<summary>Show answer</summary>

**D. The request is denied**

An explicit Deny in any applicable policy always overrides an Allow.

</details>

### 15. Configuration compliance

Security wants to know when any EBS volume is unencrypted, and keep a history of changes. Which service fits?

- **A.** AWS Cost Explorer
- **B.** AWS Config
- **C.** AWS Direct Connect
- **D.** Amazon CloudFront

<details>
<summary>Show answer</summary>

**B. AWS Config**

AWS Config records resource configuration over time and evaluates it against rules, such as a check for encrypted volumes.

</details>

### 16. Certificate renewal

A public TLS certificate on an Application Load Balancer must renew without manual work. What should be used?

- **A.** An IAM access key
- **B.** A DNS-validated certificate from AWS Certificate Manager
- **C.** A certificate imported into ACM from another provider
- **D.** A self-signed certificate

<details>
<summary>Show answer</summary>

**B. A DNS-validated certificate from AWS Certificate Manager**

ACM renews its own DNS-validated certificates automatically while the DNS record stays in place and the certificate is in use. Imported certificates are not renewed by ACM.

</details>

## Domain 5: Networking and Content Delivery (18%)

### 17. Network path

An EC2 instance can't reach an RDS database in the same VPC. Which tool finds the component blocking the path without sending packets?

- **A.** Amazon Macie
- **B.** AWS Cost Explorer
- **C.** VPC Reachability Analyzer
- **D.** AWS Trusted Advisor

<details>
<summary>Show answer</summary>

**C. VPC Reachability Analyzer**

Reachability Analyzer checks the configuration between a source and destination and shows what blocks it, such as a security group.

</details>

### 18. Stateless rules

Inbound HTTPS is allowed in a network ACL, but clients get no response. What is most likely missing?

- **A.** An inbound rule for ICMP
- **B.** A second internet gateway
- **C.** A larger CIDR block
- **D.** An outbound rule for ephemeral ports

<details>
<summary>Show answer</summary>

**D. An outbound rule for ephemeral ports**

Network ACLs are stateless, so the response needs its own outbound rule. Security groups are stateful and allow it automatically.

</details>

### 19. 502 errors

An Application Load Balancer returns HTTP 502 errors. What does this usually mean?

- **A.** A target closed the connection or sent an invalid response
- **B.** A target did not respond before the idle timeout ended
- **C.** No healthy targets are registered
- **D.** The client sent an oversized header

<details>
<summary>Show answer</summary>

**A. A target closed the connection or sent an invalid response**

A 502 points to a bad or broken response from a target. No available healthy targets usually gives a 503, and a target timeout gives a 504.

</details>

### 20. Hybrid DNS

On-premises servers must resolve names in a Route 53 private hosted zone over a VPN. What should be created in the VPC?

- **A.** A Route 53 Resolver inbound endpoint
- **B.** A Route 53 Resolver outbound endpoint
- **C.** A CloudFront distribution
- **D.** A public hosted zone

<details>
<summary>Show answer</summary>

**A. A Route 53 Resolver inbound endpoint**

An inbound endpoint lets on-premises DNS servers forward queries into the VPC. An outbound endpoint is for queries going from the VPC to on-premises DNS.

</details>

---

## Keep going

- [Free AWS CloudOps Engineer – Associate practice exam (SOA-C03): 25 more questions, timed, no signup](https://cloudexampro.com/aws-certified-cloudops-engineer-associate-soa-c03-free-exam/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS CloudOps Engineer – Associate cheat sheet (SOA-C03)](https://cloudexampro.com/aws-soa-c03-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS CloudOps Engineer – Associate study guide (SOA-C03)](https://cloudexampro.com/soa-c03-study-guide/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [Service comparisons](../study/service-comparisons.md)

Found a mistake? [Open an issue](https://github.com/azizfaridf-lang/aws-practice-questions/issues/new/choose).
