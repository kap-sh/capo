# aws-sdk-iam-policy-builder

## 0.2.0

### Minor Changes

- 9acd0a5: feat: declare support for Python 3.15

## 0.1.0

### Minor Changes

- c45b1cf: feat(iam-policy-builder): write and read IAM policies as typed dicts

  A new package, `capo-iam-policy-builder`, for the policies that S3, IAM, KMS, SQS and other services take as a JSON string. A policy is a plain dict in the shape of its JSON, so the examples in the AWS docs work as they are, and your editor and type checker find a misspelled element or condition operator.

  ```python
  from capo_iam_policy_builder import policy_from_json, policy_to_json
  from capo_s3 import AsyncS3Client

  policy = policy_to_json(
      {
          "Version": "2012-10-17",
          "Statement": {
              "Effect": "Allow",
              "Principal": {"Service": "cloudtrail.amazonaws.com"},
              "Action": "s3:PutObject",
              "Resource": "arn:aws:s3:::my-bucket/*",
              "Condition": {"StringEquals": {"aws:SourceAccount": "123456789012"}},
          },
      }
  )

  async with AsyncS3Client() as s3:
      await s3.put_bucket_policy("my-bucket", policy)

      response = await s3.get_bucket_policy("my-bucket")
      for statement in policy_from_json(response.get("policy", ""))["Statement"]:
          print(statement["Effect"], statement.get("Action"))  # Allow ['s3:PutObject']
  ```

  `policy_from_json` always returns lists, even where the JSON has a single value, and decodes the URL-encoded policies that IAM returns. Only the types check a policy: neither function validates it when your program runs.

- 9463a54: feat!: require Python 3.11, drop Python 3.10

  Python 3.10 reached its end of life in October 2026, so every package now declares `requires-python = ">=3.11"`. On Python 3.10, `pip` and `uv` keep resolving to the last release that supported it; upgrade to Python 3.11 or newer to get this release and the ones after it.
