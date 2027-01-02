# AWS Certified Data Engineer – Associate Practice Questions (DEA-C01)

20 original DEA-C01 questions with explanations. Pick an answer before you open the solution.

[Take these as an interactive quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#dea-c01) · [Official exam guide](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html) · [All exams](../README.md)

| Exam fact | Value |
| --- | --- |
| Questions | 65 (50 scored, 15 unscored) |
| Time | 130 minutes |
| Passing score | 720 on a scale of 100–1,000 |

## Domain 1: Data Ingestion and Transformation (34%)

### 1. Streaming ingestion

Clickstream events must arrive in Amazon S3 within a few minutes, with no servers or consumer code to manage. Which service fits best?

- **A.** Amazon MSK with self-managed consumers
- **B.** Amazon Data Firehose
- **C.** Amazon Kinesis Data Streams with a custom consumer
- **D.** AWS DataSync on a schedule

<details>
<summary>Show answer</summary>

**B. Amazon Data Firehose**

Firehose buffers streaming data and delivers it to S3 with no consumer to write. Data Streams needs a consumer, and DataSync moves files rather than event streams.

</details>

### 2. Replaying records

Several applications must read the same event stream independently and replay the last 24 hours after a bug. Which service fits?

- **A.** Amazon SQS standard queue
- **B.** Amazon Kinesis Data Streams
- **C.** Amazon SNS
- **D.** Amazon Data Firehose

<details>
<summary>Show answer</summary>

**B. Amazon Kinesis Data Streams**

Data Streams retains records, so several consumers can read and re-read them. A message deleted from an SQS queue can't be read again.

</details>

### 3. Change data capture

A company must copy an on-premises Oracle database to AWS and keep replicating changes until cutover. Which service fits?

- **A.** AWS Storage Gateway
- **B.** AWS Glue crawlers
- **C.** Amazon Athena
- **D.** AWS Database Migration Service

<details>
<summary>Show answer</summary>

**D. AWS Database Migration Service**

DMS can do a full load followed by ongoing replication with change data capture.

</details>

### 4. Incremental ETL

An AWS Glue job runs every hour and keeps reprocessing old files in S3. Which feature makes it process only new data?

- **A.** Partition projection
- **B.** Flex execution
- **C.** Worker auto scaling
- **D.** Job bookmarks

<details>
<summary>Show answer</summary>

**D. Job bookmarks**

Job bookmarks track what a job has already processed. Partition projection speeds up Athena's partition handling and doesn't track job state.

</details>

### 5. Columnar formats

Analysts query a few columns from large CSV files in S3, and scans are slow and costly. Which transformation helps most?

- **A.** Split each file into 1 KB files
- **B.** Encrypt the files with SSE-KMS
- **C.** Convert the files to partitioned Parquet
- **D.** Convert the files to JSON

<details>
<summary>Show answer</summary>

**C. Convert the files to partitioned Parquet**

Parquet is columnar, so queries read only the columns they need, and partitions skip irrelevant data. Many tiny files usually make queries slower.

</details>

### 6. Workflow orchestration

A pipeline runs a Glue job, then a Lambda check, and must branch and retry on failure using a serverless service. Which service fits?

- **A.** Amazon SQS
- **B.** AWS Step Functions
- **C.** Amazon EMR
- **D.** AWS Batch

<details>
<summary>Show answer</summary>

**B. AWS Step Functions**

Step Functions coordinates steps with branching, retries and error handling. Batch runs containerized jobs, and EMR runs big data frameworks.

</details>

### 7. Distributed processing

A team has existing Apache Spark code and wants full control of cluster configuration and Spark versions. Which option fits best?

- **A.** Amazon EMR on EC2
- **B.** AWS Glue DataBrew
- **C.** AWS Lambda
- **D.** Amazon Managed Grafana

<details>
<summary>Show answer</summary>

**A. Amazon EMR on EC2**

EMR on EC2 gives control over instances, configuration and framework versions. DataBrew is a visual, no-code data preparation tool.

</details>

## Domain 2: Data Store Management (26%)

### 8. Ad hoc SQL on S3

Analysts run occasional SQL queries on Parquet files in S3 and don't want to manage infrastructure. Which service fits?

- **A.** Amazon RDS
- **B.** Amazon ElastiCache
- **C.** Amazon DynamoDB
- **D.** Amazon Athena

<details>
<summary>Show answer</summary>

**D. Amazon Athena**

Athena is serverless SQL over data in S3, and by default you pay for the data each query scans.

</details>

### 9. Redshift distribution

Two large Amazon Redshift tables are often joined on customer_id. How can the team reduce data movement between nodes during the join?

- **A.** Use customer_id as the distribution key on both tables
- **B.** Turn on automated snapshots
- **C.** Use customer_id as the sort key on one of the tables
- **D.** Use EVEN distribution on both tables

<details>
<summary>Show answer</summary>

**A. Use customer_id as the distribution key on both tables**

With the same distribution key, matching rows sit on the same slice, so the join needs less redistribution. Sort keys help filter and order data, but don't control which node holds a row.

</details>

### 10. Schema discovery

New datasets land in S3 each week. The team wants table definitions created in the Data Catalog automatically. What should it use?

- **A.** Amazon Macie
- **B.** S3 Inventory
- **C.** An AWS Glue crawler
- **D.** Amazon EventBridge

<details>
<summary>Show answer</summary>

**C. An AWS Glue crawler**

Crawlers inspect data, infer the schema and create or update Data Catalog tables. Macie looks for sensitive data.

</details>

### 11. DynamoDB expiry

Session records in DynamoDB should be removed about a day after they are created, without using write capacity. What should be used?

- **A.** DynamoDB Streams
- **B.** On-demand backup
- **C.** Time to Live (TTL)
- **D.** A scheduled Lambda function that scans and deletes

<details>
<summary>Show answer</summary>

**C. Time to Live (TTL)**

TTL deletes expired items in the background without consuming write throughput. Deletion isn't instant, so filter out expired items if that matters.

</details>

### 12. Transactional data lake

A data lake on S3 needs row-level updates, deletes and time travel. Which table format supports this?

- **A.** Plain CSV
- **B.** Gzip-compressed JSON
- **C.** Apache Iceberg
- **D.** Apache Avro files with no table format

<details>
<summary>Show answer</summary>

**C. Apache Iceberg**

Iceberg is an open table format with ACID transactions, row-level changes and snapshots. Parquet, Avro and CSV are file formats without those table features.

</details>

## Domain 3: Data Operations and Support (22%)

### 13. Data quality

Before publishing a table, a Glue pipeline must check that a column has no nulls and the row count is in range. Which feature fits?

- **A.** Amazon GuardDuty
- **B.** AWS Config rules
- **C.** Amazon Inspector
- **D.** AWS Glue Data Quality

<details>
<summary>Show answer</summary>

**D. AWS Glue Data Quality**

Glue Data Quality evaluates rules written in DQDL. AWS Config evaluates the configuration of AWS resources.

</details>

### 14. Athena cost

Queries on a table partitioned by date still scan the entire table. What is the most likely cause?

- **A.** The results are saved to S3
- **B.** The table definition is stored in the Data Catalog
- **C.** The queries don't filter on the partition column
- **D.** The bucket uses SSE-S3 encryption

<details>
<summary>Show answer</summary>

**C. The queries don't filter on the partition column**

Partition pruning only happens when the query filters on the partition column, for example in the WHERE clause.

</details>

### 15. Spark skew

In a Spark job, most tasks finish in seconds but one runs for an hour. What is the most likely cause?

- **A.** Data skew on the join or grouping key
- **B.** S3 versioning
- **C.** Columnar file format
- **D.** Too many worker nodes

<details>
<summary>Show answer</summary>

**A. Data skew on the join or grouping key**

When one key has far more rows than the others, a single task does most of the work. Salting the key or broadcasting the smaller table can help.

</details>

### 16. Monitoring pipelines

A team needs an alert whenever a Glue job fails, with the least custom code. What should it use?

- **A.** An Amazon EventBridge rule that sends to Amazon SNS
- **B.** A Lambda function that polls the job status every second
- **C.** An S3 lifecycle rule
- **D.** A daily manual check of the console

<details>
<summary>Show answer</summary>

**A. An Amazon EventBridge rule that sends to Amazon SNS**

Glue sends job state changes to EventBridge. A rule can match failures and notify an SNS topic without polling.

</details>

## Domain 4: Data Security and Governance (18%)

### 17. Fine-grained permissions

Analysts may query a data lake table but must not see the salary column. Which service gives column-level permissions?

- **A.** AWS Lake Formation
- **B.** Amazon VPC security groups
- **C.** Amazon S3 bucket ACLs
- **D.** AWS Shield

<details>
<summary>Show answer</summary>

**A. AWS Lake Formation**

Lake Formation manages table, column and row-level permissions for data in the Data Catalog. S3 permissions apply to objects, not columns.

</details>

### 18. Finding sensitive data

A company needs to discover which S3 objects contain personal information. Which service fits?

- **A.** AWS Artifact
- **B.** Amazon Macie
- **C.** Amazon Inspector
- **D.** AWS WAF

<details>
<summary>Show answer</summary>

**B. Amazon Macie**

Macie discovers and reports sensitive data in S3. Inspector looks for software vulnerabilities and network exposure.

</details>

### 19. Encryption control

A company must control who can use the encryption key for its S3 data and audit every use. Which option fits?

- **A.** An S3 presigned URL
- **B.** SSE-KMS with a customer managed key
- **C.** Client-side compression
- **D.** SSE-S3

<details>
<summary>Show answer</summary>

**B. SSE-KMS with a customer managed key**

A customer managed key has its own key policy, and CloudTrail records its use. With SSE-S3, Amazon S3 manages the keys.

</details>

### 20. Redshift access

Database users should sign in to Amazon Redshift without long-term database passwords. What should they use?

- **A.** An S3 access point
- **B.** A shared admin password in a wiki
- **C.** A public cluster endpoint
- **D.** IAM-based temporary credentials

<details>
<summary>Show answer</summary>

**D. IAM-based temporary credentials**

Redshift can issue temporary database credentials based on IAM permissions, so there is no shared long-term password.

</details>

---

## Keep going

- [Free AWS Data Engineer – Associate practice exam (DEA-C01): 25 more questions, timed, no signup](https://cloudexampro.com/aws-certified-data-engineer-associate-dea-c01-free-exam/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Data Engineer – Associate cheat sheet (DEA-C01)](https://cloudexampro.com/aws-dea-c01-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Data Engineer – Associate study guide (DEA-C01)](https://cloudexampro.com/aws-data-engineer-dea-c01-guide/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [Service comparisons](../study/service-comparisons.md)

Found a mistake? [Open an issue](https://github.com/azizfaridf-lang/aws-practice-questions/issues/new/choose).
