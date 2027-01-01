# AWS services closed to new customers: check your study notes

Many courses and notes still teach services that new AWS customers can no longer start using. AWS calls this stage **maintenance**: existing customers can keep using the service, but new customers can't sign up and AWS won't add features.

Source: [AWS General Reference, Services in Maintenance](https://docs.aws.amazon.com/general/latest/gr/maintenance_services.html). Checked against a copy from December 31, 2026. AWS updates the list, so confirm there before you rely on it.

[Back to the questions](../README.md)

## Most likely to appear in old study material

| Area | In maintenance |
| --- | --- |
| Generative AI | Amazon Bedrock Agents Classic, Amazon Q Business, Amazon Kendra |
| Machine learning | SageMaker AI features: Clarify, Model Monitor, Ground Truth, A2I, Debugger and Role Manager |
| Older AI services | Amazon Forecast, Amazon Fraud Detector, Amazon Monitron |
| Storage | S3 Select, S3 Glacier Select, S3 Object Lambda, FSx File Gateway |
| Developer tools | AWS Cloud9, Amazon CodeCatalyst, Amazon CodeGuru Reviewer, AWS App Runner |
| Operations | Systems Manager Change Manager, Incident Manager and Application Manager; CloudTrail Lake |
| Governance | AWS Audit Manager, Service Catalog AppRegistry |
| Migration | AWS Migration Hub, AWS Application Discovery Service |
| Data | Timestream for LiveAnalytics, AWS Glue Ray jobs, Amazon CloudSearch |
| Reliability | Application Recovery Controller readiness checks |
| Identity | Simple AD, Cognito Sync |

Only the named feature is affected. For example, Amazon Cognito user pools, AWS Glue Spark jobs and CloudTrail trails are not on the list.

## One replacement to know: Bedrock Agents

Amazon Bedrock Agents is now **Amazon Bedrock Agents Classic**, and it closed to new customers on July 30, 2026. AWS points new projects to **Amazon Bedrock AgentCore**. Bedrock models, Knowledge Bases and Guardrails are not affected. ([AWS announcement](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html))

## What this means for your exam

- **Your exam guide decides what is in scope.** A service can be in maintenance and still appear in a current guide. Check the in-scope list for your exam version.
- **Learn the job, not just the name.** Explaining a model's prediction is still worth knowing, even though SageMaker Clarify is closed to new customers.
- **Don't plan labs around these services** if your AWS account is new.

Spotted a change? Open an issue with a link to the AWS page.
