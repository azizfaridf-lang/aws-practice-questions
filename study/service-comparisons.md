# AWS services that look alike: how to tell them apart

Most wrong answers come from two services that both sound right. Find the clue in the question, then match it here.

[Back to the questions](../README.md)

## Messaging and events

| If the question says | Think | Not |
| --- | --- | --- |
| Hold work until a consumer is ready | **SQS** | SNS, which pushes right away |
| Send one message to many subscribers | **SNS** | One shared SQS queue, where consumers compete |
| Route events by their content, or react to AWS service events | **EventBridge** | SNS, which has simpler filtering and fewer built-in sources |
| Replay records, or read them from several apps in order per shard | **Kinesis Data Streams** | SQS, where a processed message is deleted |
| Deliver a stream to S3 or Redshift with no consumer code | **Data Firehose** | Kinesis Data Streams |
| Coordinate steps with branches and retries | **Step Functions** | EventBridge |

[Full guide to SQS, SNS, EventBridge and Kinesis](https://cloudexampro.com/sqs-vs-sns-vs-eventbridge-vs-kinesis/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)

## Security and monitoring

| If the question says | Think | Not |
| --- | --- | --- |
| Who made this API call? | **CloudTrail** | CloudWatch |
| What changed in this resource, and is it compliant? | **AWS Config** | CloudTrail |
| How is it performing? Send an alarm | **CloudWatch** | CloudTrail |
| Detect suspicious activity in the account | **GuardDuty** | Inspector |
| Find software vulnerabilities | **Inspector** | GuardDuty |
| Find personal data in S3 | **Macie** | Inspector |
| Collect findings from several security services | **Security Hub** | GuardDuty |
| Download an AWS compliance report | **AWS Artifact** | AWS Config |
| Block SQL injection | **AWS WAF** | Shield Standard, which covers common network and transport layer DDoS attacks |
| Rotate a database password automatically | **Secrets Manager** | Parameter Store, which has no built-in rotation |

## Storage

| If the question says | Think | Not |
| --- | --- | --- |
| Objects retrieved by key | **S3** | EBS |
| A disk for one EC2 instance | **EBS** | EFS |
| Shared files for many Linux instances | **EFS** | EBS |
| Shared files for Windows, over SMB | **FSx for Windows File Server** | EFS |
| High-performance computing | **FSx for Lustre** | EFS |
| Rare access, but must open immediately | **S3 Standard-IA** | Glacier Deep Archive |
| Unknown or changing access pattern | **S3 Intelligent-Tiering** | S3 Standard-IA |

## Databases and analytics

| If the question says | Think | Not |
| --- | --- | --- |
| Automatic failover | **RDS Multi-AZ** | Read replica |
| Offload read traffic | **Read replica** | The single standby in a Multi-AZ DB instance deployment, which serves no reads |
| Key-value lookups with low latency at any scale | **DynamoDB** | RDS |
| The same few rows, read constantly | **ElastiCache** | A larger database |
| Occasional SQL on files in S3 | **Athena** | A Redshift cluster |
| A data warehouse with heavy, regular BI queries | **Redshift** | Athena |
| Column-level permissions on a data lake | **Lake Formation** | S3 bucket policies |

## Networking

| If the question says | Think | Not |
| --- | --- | --- |
| Route by URL path or host name | **Application Load Balancer** | Network Load Balancer |
| TCP or UDP, static IPs, very high throughput | **Network Load Balancer** | Application Load Balancer |
| Cache web content near users | **CloudFront** | Global Accelerator |
| Static anycast IPs for TCP or UDP across Regions | **Global Accelerator** | CloudFront |
| Private access to S3 or DynamoDB with no hourly charge | **Gateway endpoint** | NAT gateway |
| Private access to most other AWS services | **Interface endpoint (PrivateLink)** | Gateway endpoint |
| Allow rules that remember the connection | **Security group** (stateful) | Network ACL (stateless) |
| A dedicated physical connection to AWS | **Direct Connect** | Site-to-Site VPN, which uses the internet |

[ALB vs NLB in detail](https://cloudexampro.com/aws-topics/alb-vs-nlb/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)

## Cost

| If the question says | Think | Not |
| --- | --- | --- |
| Estimate the cost of something not built yet | **Pricing Calculator** | Cost Explorer |
| Explore past spending | **Cost Explorer** | Budgets |
| Alert when spending is forecast to pass a limit | **AWS Budgets** | Cost Explorer |
| Alert on unusual spending | **Cost Anomaly Detection** | Budgets |
| Discount that also covers Fargate and Lambda | **Compute Savings Plan** | EC2 Instance Savings Plan |
| Lowest price, and the work can be interrupted | **Spot Instances** | On-Demand |

[EC2 pricing models explained](https://cloudexampro.com/aws-ec2-pricing-models-explained/?utm_source=github&utm_medium=referral&utm_campaign=aws_practice_repo)

## Generative AI

| If the question says | Think | Not |
| --- | --- | --- |
| Answer from documents that change often | **RAG** | Fine-tuning |
| Learn a style or task from many labeled examples | **Fine-tuning** | RAG |
| Put a few examples in the prompt | **Few-shot prompting** | Fine-tuning |
| Use foundation models through one API | **Amazon Bedrock** | SageMaker AI |
| Build, train and host your own models | **SageMaker AI** | Bedrock |
| Block topics or mask personal data | **Bedrock Guardrails** | A longer prompt |
