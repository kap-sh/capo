# IAM policy documents

`capo-iam-policy-builder` is a package of its own, not a service client: install it
next to the clients that take the policy, and import `capo_iam_policy_builder`.
It has no client, so `op_doc.py` does not apply to it.

Use `capo-iam-policy-builder` with plain dictionaries and AWS's exact key
names, such as `Statement`, `Effect`, and `Action`. Both helpers run locally.
Await only async service calls.

| Task | Helper | Types |
| --- | --- | --- |
| Write a JSON string for an AWS client | `policy_to_json(policy)` | `PolicyLike`, `StatementLike`, `PrincipalLike`, `ConditionLike` |
| Read JSON into a mutable dictionary | `policy_from_json(document)` | `Policy`, `Statement`, `Principal`, `Condition` |

Use the `Like` types when building a document from scratch. When editing
a parsed policy, append a `Statement` with lists for actions and resources.

## Choose the policy first

| Policy | Principal | Example client call |
| --- | --- | --- |
| Inline permissions for a role | Omit `Principal` | `iam.put_role_policy(role_name, policy_name, document)` |
| Trust policy for a new role | Specify who can assume it. Omit `Resource`. | `iam.create_role(role_name, trust_json)` |
| S3 bucket policy | Identify the caller in `Principal` | `s3.put_bucket_policy(bucket, bucket_json)` |

## Write an identity policy

`PolicyLike` requires `Version` and `Statement`. Use `"2012-10-17"` for new
policies. This example lets a role list and read objects under `reports/`.
Listing uses the bucket ARN and a prefix condition. Reading uses the object
ARN pattern.

```python
from capo_iam_policy_builder import PolicyLike, StatementLike, policy_to_json

bucket_arn = "arn:aws:s3:::example-bucket"
read: StatementLike = {
    "Effect": "Allow",
    "Action": "s3:GetObject",
    "Resource": f"{bucket_arn}/reports/*",
}
permissions: PolicyLike = {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "s3:ListBucket",
            "Resource": bucket_arn,
            "Condition": {"StringLike": {"s3:prefix": "reports/*"}},
        },
        read,
    ],
}
document = policy_to_json(permissions)
```

Pass the compact string directly to the client. Calling `json.dumps` on it
would encode it twice. Use `policy_to_json(permissions, indent=2)` for review.

## Write a role trust policy

A single statement can be a dictionary. This trust policy lets Lambda
assume the role. Attach the role's permissions separately.

```python
from capo_iam_policy_builder import policy_to_json

trust_json = policy_to_json({
    "Version": "2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Principal": {"Service": "lambda.amazonaws.com"},
        "Action": "sts:AssumeRole",
    },
})
```

## Read and edit an existing policy

Pass plain JSON or IAM's percent-encoded JSON directly to `policy_from_json`.
For `iam.get_role_policy`, use `response["policy_document"]`. For
`s3.get_bucket_policy`, use `response["policy"]` when present.

This example reads an existing bucket policy and returns a proposed change
without applying it. Use a specific, trusted role ARN. Review the full
document before replacing the bucket policy. If the read fails, handle the
service error before deciding whether to create a policy.

```python
from capo_iam_policy_builder import Statement, policy_from_json, policy_to_json
from capo_s3 import AsyncS3Client


async def preview_bucket_policy(s3: AsyncS3Client, bucket: str, role_arn: str) -> str:
    response = await s3.get_bucket_policy(bucket)
    raw = response.get("policy")
    if not raw:
        raise ValueError("Expected an existing bucket policy")
    policy = policy_from_json(raw)
    if any(s.get("Sid") == "ReadReports" for s in policy["Statement"]):
        raise ValueError("Review the existing ReadReports statement")

    grant: Statement = {
        "Sid": "ReadReports",
        "Effect": "Allow",
        "Principal": {"AWS": [role_arn]},
        "Action": ["s3:GetObject"],
        "Resource": [f"arn:aws:s3:::{bucket}/reports/*"],
        "Condition": {"Bool": {"aws:SecureTransport": ["true"]}},
    }
    policy["Statement"].append(grant)
    return policy_to_json(policy, indent=2)
```

### What changes on read

- `Statement` becomes a list. Present `Action`, `NotAction`, `Resource`, and
  `NotResource` values become lists too. Optional keys can still be absent.
- `Principal` and `NotPrincipal` keep a bare `"*"` unchanged. Inside a principal
  dictionary, each value becomes a list. `{"AWS": "*"}` becomes `{"AWS": ["*"]}`.
- Conditions accept strings, numbers, and booleans when writing. Reading gives
  lists of strings. For example, `True` becomes `["true"]` and `10` becomes `["10"]`.
- A missing `Version` becomes `"2008-10-17"`. Check the language version when
  editing a legacy policy. A round trip can change the JSON representation.

## Checks and errors

- `policy_from_json` expects a policy. Empty or malformed JSON raises
  `json.JSONDecodeError`. An object missing `Statement` raises `KeyError`.
- A type checker can catch misspelled elements, invalid effects, and unknown
  `ConditionOperator` values. The helpers don't validate IAM permissions.
  Check action names, resource ARNs, condition keys, and principals separately.
- Never pair `Action` with `NotAction`, `Resource` with `NotResource`, or
  `Principal` with `NotPrincipal` in one statement. Use IAM Access Analyzer
  for policy validation when needed.
