# capo-iam-policy-builder: typed IAM policy documents for Python

`capo-iam-policy-builder` writes IAM policies to JSON and reads them back. A policy is a plain dict in the shape of its JSON, so every example in the AWS docs works as it is. The dict is typed: your editor completes the elements, and your type checker finds a misspelled one before AWS does.

It calls no AWS service, so it works with any client that takes a policy: S3, IAM, KMS, SQS, SNS, Lambda and many more. It is part of [capo](https://capo-sdk.dev/). Documentation: [https://capo-sdk.dev/services/iam-policy-builder/](https://capo-sdk.dev/services/iam-policy-builder/)

## Installation

```
pip install capo-iam-policy-builder
```

## Write a policy

This example also uses `capo-s3`:

```python
from capo_iam_policy_builder import policy_to_json
from capo_s3 import S3Client

policy = policy_to_json(
    {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {"Service": "cloudtrail.amazonaws.com"},
                "Action": "s3:PutObject",
                "Resource": "arn:aws:s3:::my-bucket/*",
                "Condition": {
                    "StringEquals": {"aws:SourceAccount": "123456789012"},
                    "Bool": {"aws:SecureTransport": True},
                },
            }
        ],
    }
)

with S3Client() as s3:
    s3.put_bucket_policy("my-bucket", policy=policy)
```

As in JSON, a single value does not need a list. `policy_to_json(..., indent=2)` writes the policy over several lines.

## Read and change a policy

```python
from capo_iam_policy_builder import policy_from_json, policy_to_json
from capo_s3 import S3Client

with S3Client() as s3:
    response = s3.get_bucket_policy("my-bucket")
    policy = policy_from_json(response.get("policy", ""))

    for statement in policy["Statement"]:
        print(statement["Effect"], statement.get("Action", []))

    policy["Statement"].append(
        {
            "Effect": "Deny",
            "Principal": "*",
            "Action": ["s3:DeleteObject"],
            "Resource": ["arn:aws:s3:::my-bucket/*"],
        }
    )
    s3.put_bucket_policy("my-bucket", policy=policy_to_json(policy))
```

A policy that was read always has lists, even where the JSON has a single value, so there is one shape to handle. IAM returns its policies URL-encoded. `policy_from_json` takes both forms, so there is nothing to decode first.

## Types

To build a policy in parts, annotate them:

```python
from capo_iam_policy_builder import StatementLike, policy_to_json


def read_only(bucket: str) -> StatementLike:
    return {
        "Effect": "Allow",
        "Action": ["s3:GetObject", "s3:ListBucket"],
        "Resource": [f"arn:aws:s3:::{bucket}", f"arn:aws:s3:::{bucket}/*"],
    }


policy = policy_to_json(
    {"Version": "2012-10-17", "Statement": [read_only("logs"), read_only("reports")]}
)
```

`PolicyLike`, `StatementLike`, `PrincipalLike` and `ConditionLike` are what `policy_to_json` takes. `Policy`, `Statement`, `Principal` and `Condition` are what `policy_from_json` returns.

## What is checked

Your type checker checks the elements, their values and the condition operators. Nothing is checked when your program runs: `policy_to_json` writes what it is given, and `policy_from_json` expects a policy.

The names of actions, resources and condition keys are not checked. AWS checks them when you send the policy.
