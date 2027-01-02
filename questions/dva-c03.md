# AWS Certified Developer – Associate Practice Questions (DVA-C03)

20 original DVA-C03 questions with explanations. Pick an answer before you open the solution.

[Take these as an interactive quiz](https://azizfaridf-lang.github.io/aws-practice-questions/#dva-c03) · [Official exam guide](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html) · [All exams](../README.md)

| Exam fact | Value |
| --- | --- |
| Questions | 65 (50 scored, 15 unscored) |
| Time | 130 minutes |
| Passing score | 720 on a scale of 100–1,000 |

## Domain 1: Development with AWS Services (30%)

### 1. Idempotent consumers

A Lambda function processes messages from an SQS standard queue and sometimes charges a customer twice. What is the best fix?

- **A.** Increase the function's memory so that each message finishes before the next one
- **B.** Turn on short polling
- **C.** Increase the batch size
- **D.** Make the processing idempotent by recording each processed order ID

<details>
<summary>Show answer</summary>

**D. Make the processing idempotent by recording each processed order ID**

Standard queues deliver at least once, so a message can arrive again. Checking a stored order ID makes a repeat harmless.

</details>

### 2. Visibility timeout

A consumer takes 90 seconds to process each SQS message. Messages are processed again while the first attempt is still running. What should change?

- **A.** Add a delivery delay of 90 seconds
- **B.** Turn on content-based deduplication
- **C.** Reduce the message retention period
- **D.** Increase the visibility timeout above the processing time

<details>
<summary>Show answer</summary>

**D. Increase the visibility timeout above the processing time**

The visibility timeout hides a message while it is being processed. A delivery delay only postpones the first delivery.

</details>

### 3. DynamoDB Query vs Scan

An application reads all orders for one customer by scanning the whole DynamoDB table. The partition key is customerId. What should it use?

- **A.** Query
- **B.** Parallel Scan
- **C.** TransactWriteItems
- **D.** Scan with a filter expression

<details>
<summary>Show answer</summary>

**A. Query**

Query reads only the items with that partition key. A filter on a Scan is applied after the items are read, so it still uses the read capacity.

</details>

### 4. Conditional writes

Two users may edit the same DynamoDB item at once. The application must reject a save based on old data. What should it use?

- **A.** A conditional write that checks a version attribute
- **B.** An eventually consistent read before each write
- **C.** DynamoDB TTL
- **D.** A larger write capacity setting

<details>
<summary>Show answer</summary>

**A. A conditional write that checks a version attribute**

This is optimistic locking: the write succeeds only if the version is still the one that was read.

</details>

### 5. SDK retries

An application gets occasional throttling errors from an AWS API. What should the developer do first?

- **A.** Create a new IAM user for each call
- **B.** Retry immediately in a tight loop
- **C.** Ignore the failed calls
- **D.** Retry with exponential backoff and jitter

<details>
<summary>Show answer</summary>

**D. Retry with exponential backoff and jitter**

Backoff with jitter spreads retries out, so the client stops adding to the overload. AWS SDKs include configurable retry behavior.

</details>

### 6. Lambda layers

Ten Lambda functions use the same large library. How can the team share it without copying it into every deployment package?

- **A.** Put it in a dead-letter queue
- **B.** Publish it as a Lambda layer
- **C.** Add it to an API Gateway stage
- **D.** Store it in an environment variable

<details>
<summary>Show answer</summary>

**B. Publish it as a Lambda layer**

A layer holds shared code or libraries that several functions can use.

</details>

## Domain 2: Security (26%)

### 7. Presigned URLs

Users must upload files straight to a private S3 bucket for ten minutes, without AWS credentials. What should the backend return?

- **A.** A CloudFormation template
- **B.** A presigned URL
- **C.** A public bucket policy
- **D.** The bucket owner's access keys

<details>
<summary>Show answer</summary>

**B. A presigned URL**

A presigned URL gives time-limited permission for one operation, based on the permissions of whoever created it.

</details>

### 8. User sign-in

A mobile app needs sign-up, sign-in and JSON Web Tokens for its API. Which service provides a user directory?

- **A.** Amazon Cognito user pools
- **B.** Amazon Cognito identity pools
- **C.** AWS Certificate Manager
- **D.** AWS STS alone

<details>
<summary>Show answer</summary>

**A. Amazon Cognito user pools**

User pools authenticate users and issue tokens. Identity pools exchange an identity for temporary AWS credentials.

</details>

### 9. Envelope encryption

An application must encrypt 50 MB files on the client with AWS KMS. Why should it call GenerateDataKey instead of Encrypt?

- **A.** GenerateDataKey uploads the file to KMS and returns an encrypted copy of it
- **B.** KMS Encrypt accepts only small payloads, so files are encrypted with a data key
- **C.** Encrypt works only with objects in S3
- **D.** GenerateDataKey makes the KMS key public

<details>
<summary>Show answer</summary>

**B. KMS Encrypt accepts only small payloads, so files are encrypted with a data key**

Direct KMS encryption with a symmetric key is limited to 4,096 bytes. In envelope encryption, the data key encrypts the file and KMS encrypts the data key.

</details>

### 10. AI service privacy

A Lambda function in a VPC sends customer text to Amazon Bedrock. The traffic must stay off the public internet. What should the developer add?

- **A.** An S3 gateway endpoint
- **B.** An interface VPC endpoint for Bedrock
- **C.** A public subnet and internet gateway
- **D.** A longer function timeout

<details>
<summary>Show answer</summary>

**B. An interface VPC endpoint for Bedrock**

An interface endpoint uses AWS PrivateLink to reach Bedrock privately. S3 gateway endpoints only carry S3 traffic.

</details>

### 11. Agent permissions

An AI agent can issue refunds through an API. What best limits the damage if the agent is manipulated by a malicious prompt?

- **A.** A higher model temperature
- **B.** A longer system prompt that tells the agent to be careful
- **C.** Narrow tool permissions, plus human approval for refunds
- **D.** Administrator access, so calls never fail

<details>
<summary>Show answer</summary>

**C. Narrow tool permissions, plus human approval for refunds**

Least privilege limits what the agent can do, and human approval stops a sensitive action before it happens. A prompt alone is not a security boundary.

</details>

## Domain 3: Testing and Deployment (22%)

### 12. Canary deployments

A team wants 10% of Lambda traffic on a new version for ten minutes, with automatic rollback on errors. What should it use?

- **A.** A new AWS account for each release
- **B.** An EventBridge rule that invokes $LATEST every ten minutes
- **C.** A Lambda alias with an AWS CodeDeploy canary deployment
- **D.** A larger reserved concurrency

<details>
<summary>Show answer</summary>

**C. A Lambda alias with an AWS CodeDeploy canary deployment**

CodeDeploy shifts alias traffic between versions, and a CloudWatch alarm can trigger the rollback.

</details>

### 13. Infrastructure in code

A developer wants to define AWS resources in TypeScript and deploy them as CloudFormation stacks. Which tool fits?

- **A.** AWS CodeArtifact
- **B.** AWS X-Ray
- **C.** AWS CDK
- **D.** AWS CloudShell

<details>
<summary>Show answer</summary>

**C. AWS CDK**

The CDK synthesizes code into CloudFormation templates. CodeArtifact stores software packages.

</details>

### 14. Local testing

A developer wants to run a Lambda function on a laptop with a sample event before deploying. Which command does this?

- **A.** sam deploy --guided
- **B.** cdk bootstrap
- **C.** sam local invoke
- **D.** aws lambda publish-version

<details>
<summary>Show answer</summary>

**C. sam local invoke**

The AWS SAM CLI runs the function locally in a container. The other commands deploy, publish or prepare an account.

</details>

### 15. Build specification

Where does AWS CodeBuild look by default for the commands to run in each build phase?

- **A.** appspec.yml in the source root
- **B.** Dockerfile labels
- **C.** template.yaml in an S3 bucket
- **D.** buildspec.yml in the source root

<details>
<summary>Show answer</summary>

**D. buildspec.yml in the source root**

CodeBuild uses buildspec.yml. The appspec file is for CodeDeploy.

</details>

### 16. Stage configuration

One Lambda function must use a different table name in dev and prod, with no code change. What is the simplest approach?

- **A.** Hard-code both names and edit before release
- **B.** Set the table name in an environment variable
- **C.** Store the name in the function's /tmp folder
- **D.** Create a new programming language runtime

<details>
<summary>Show answer</summary>

**B. Set the table name in an environment variable**

Environment variables separate configuration from code. For secrets, use Secrets Manager or Parameter Store.

</details>

## Domain 4: Troubleshooting and Optimization (22%)

### 17. Distributed tracing

A request passes through API Gateway, Lambda and DynamoDB, and the team can't see which step is slow. Which service shows this?

- **A.** AWS Config
- **B.** AWS Artifact
- **C.** AWS X-Ray
- **D.** Amazon Macie

<details>
<summary>Show answer</summary>

**C. AWS X-Ray**

X-Ray traces requests across services and shows the time spent in each one.

</details>

### 18. Cold starts

A Java Lambda function behind an API has slow first responses after idle periods. Which feature keeps environments initialized and ready?

- **A.** Reserved concurrency
- **B.** A dead-letter queue
- **C.** A longer timeout
- **D.** Provisioned concurrency

<details>
<summary>Show answer</summary>

**D. Provisioned concurrency**

Provisioned concurrency keeps execution environments warm. Reserved concurrency sets a limit and guarantees a share, but doesn't initialize anything in advance.

</details>

### 19. Throttled functions

A Lambda function returns TooManyRequestsException during peaks. Which metric should the developer check first?

- **A.** Throttles and ConcurrentExecutions
- **B.** CPUCreditBalance
- **C.** HealthyHostCount
- **D.** BucketSizeBytes

<details>
<summary>Show answer</summary>

**A. Throttles and ConcurrentExecutions**

Throttling happens when invocations exceed the available concurrency. The other metrics belong to S3, EC2 and load balancers.

</details>

### 20. API caching

An API Gateway REST API gets many identical GET requests, and the backend data changes once an hour. What reduces latency and backend load?

- **A.** Turn on API caching for the stage
- **B.** Switch the integration to a mock response
- **C.** Create a usage plan with a higher quota
- **D.** Turn on request validation

<details>
<summary>Show answer</summary>

**A. Turn on API caching for the stage**

Stage caching returns stored responses for a set time. Validation and usage plans control requests, but don't reuse responses.

</details>

---

## Keep going

- [Free AWS Developer – Associate practice exam (DVA-C03): 25 more questions, timed, no signup](https://cloudexampro.com/aws-certified-developer-associate-dva-c03-free-exam/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Developer – Associate cheat sheet (DVA-C03)](https://cloudexampro.com/aws-dva-c03-cheat-sheet/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [AWS Developer – Associate study guide (DVA-C03)](https://cloudexampro.com/dva-c03-study-guide/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)
- [Service comparisons](../study/service-comparisons.md)

Found a mistake? [Open an issue](https://github.com/azizfaridf-lang/aws-practice-questions/issues/new/choose).
