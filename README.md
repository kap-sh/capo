<div align="center">

# capo

**The typed AWS SDK for Python. Async and sync, every service, one small package each.**

[![CI](https://github.com/kap-sh/capo/actions/workflows/ci.yml/badge.svg)](https://github.com/kap-sh/capo/actions/workflows/ci.yml)
[![Python](https://img.shields.io/pypi/pyversions/capo-s3?color=b42318)](https://pypi.org/project/capo-s3/)
[![License: MIT](https://img.shields.io/badge/license-MIT-b42318)](LICENSE)

[![capo-s3](https://img.shields.io/pypi/v/capo-s3?label=capo-s3&color=555)](https://capo-sdk.dev/services/s3/)
[![capo-sqs](https://img.shields.io/pypi/v/capo-sqs?label=capo-sqs&color=555)](https://capo-sdk.dev/services/sqs/)
[![capo-dynamodb](https://img.shields.io/pypi/v/capo-dynamodb?label=capo-dynamodb&color=555)](https://capo-sdk.dev/services/dynamodb/)
[![capo-secrets-manager](https://img.shields.io/pypi/v/capo-secrets-manager?label=capo-secrets-manager&color=555)](https://capo-sdk.dev/services/secrets-manager/)
[![capo-lambda](https://img.shields.io/pypi/v/capo-lambda?label=capo-lambda&color=555)](https://capo-sdk.dev/services/lambda/)
[![capo-ec2](https://img.shields.io/pypi/v/capo-ec2?label=capo-ec2&color=555)](https://capo-sdk.dev/services/ec2/)
[![capo-bedrock-runtime](https://img.shields.io/pypi/v/capo-bedrock-runtime?label=capo-bedrock-runtime&color=555)](https://capo-sdk.dev/services/bedrock-runtime/)
[![+440 more](https://img.shields.io/badge/%2B440%20more-services-b42318)](https://capo-sdk.dev/services/)

### [Read the documentation →](https://capo-sdk.dev/)

</div>

---

```python
from capo_s3 import AsyncS3Client

async with AsyncS3Client(region="eu-central-1") as s3:
    await s3.create_bucket(
        "my-bucket",
        create_bucket_configuration={"location_constraint": "eu-central-1"},
    )
    await s3.put_object("my-bucket", "hello.txt", body=b"Hello from capo!")
```

## Why capo

- **Typed end to end.** Inputs are keyword arguments and nested values are plain dicts, typed with TypedDicts: your editor completes them, your type checker checks them, and there is nothing to import.
- **Async and sync, same API.** `AsyncS3Client` and `S3Client` have the same methods. Async clients run on asyncio and trio.
- **Install only what you use.** `capo-bedrock-runtime` is 912 KiB with its dependencies. boto3 is 16 MiB, because it ships every service.
- **Batteries included.** S3 transfer manager, DynamoDB marshal helpers, RDS and DSQL auth tokens.
- **Fast.** Each operation gets its own generated serialization code, with no reflection, and import time stays flat even for EC2.
- **Runs in the browser.** The packages are pure Python, so they work in [Pyodide](https://pyodide.org).
- **Why not boto3 or AWS SDK for Python v4?** See the [comparison](https://capo-sdk.dev/comparison/).

## Install

Pick the services you need. Every package is named `capo-<service>`:

```bash
uv add capo-s3 capo-dynamodb capo-bedrock-runtime
```

Find the one you need in the [service list](https://capo-sdk.dev/services/). Every service has its own API reference site too, such as [capo-s3](https://capo-sdk.dev/services/s3/).

## Use it with a coding agent

The `capo` skill lets Claude Code, Codex and other agents look up clients, arguments and types in the packages you have installed. In Claude Code:

```
/plugin marketplace add kap-sh/capo
/plugin install capo@capo
```

For other agents: `npx skills add kap-sh/capo --skill capo`. See the [guide](https://capo-sdk.dev/agent-skill/).

> [!NOTE]
> capo is pre-1.0. The API is mostly stable, but pin your versions until 1.0.
