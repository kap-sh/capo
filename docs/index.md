---
title: capo
hide:
  - toc
---

<div class="capo-hero" markdown>

<h1 class="capo-hero__title">capo</h1>

<p class="capo-hero__tagline">Community-driven AWS SDK for Python.<br>Manage AWS services like a <a href="https://en.wikipedia.org/wiki/Caporegime">capo</a>.</p>

<div class="capo-hero__actions" markdown>

[Get started](usage.md){ .md-button .md-button--primary }
[Browse services](services.md){ .md-button }

</div>

</div>

=== "Async"

    ```python
    from capo_s3 import AsyncS3Client

    async with AsyncS3Client() as s3:
        async for page in s3.iter_list_objects_v2("my-bucket"):
            for obj in page.get("contents", []):
                print(obj.get("key"))
    ```

=== "Sync"

    ```python
    from capo_s3 import S3Client

    with S3Client() as s3:
        for page in s3.iter_list_objects_v2("my-bucket"):
            for obj in page.get("contents", []):
                print(obj.get("key"))
    ```

## Features

<div class="capo-features" markdown>

- **async and sync** — Use the same API for both async and sync code, with support for asyncio and [trio](https://trio.readthedocs.io).
- **WASM support** — Runs in WASM environments via [Pyodide](https://pyodide.org).
- **typed and documented** — Fully typed and documented for a better developer experience.
- **simple inputs** — No need to import separate parameter classes; nested inputs are fully typed via [TypedDicts](https://docs.python.org/3/library/typing.html#typing.TypedDict).
- **generated from Smithy models** — The SDK is generated from the official [Smithy](https://smithy.io) models describing AWS APIs, ensuring accuracy and consistency.
- **zero runtime overhead** — Codegen produces dedicated serialization and deserialization code for each operation, avoiding reflection.
- **interchangeable input/output** — Input and output types use the same [TypedDicts](https://docs.python.org/3/library/typing.html#typing.TypedDict), so you can pass a response directly as input when appropriate.
- **built on [zapros](https://zapros.dev)** — A modern HTTP client for Python that abstracts HTTP semantics from the transport implementation.
- **fast to import** — import time stays flat even for huge services like EC2.
- **interceptors** — Hook into the operation request/response lifecycle to inspect, log, or modify calls.
- **multiple wire protocols** — When a service speaks more than one protocol (for example AWS JSON and Smithy RPC v2 CBOR), [pick the one to use](configuration.md#wire-protocols) for the whole client or for a single call.

</div>

> **Warning**
> The API should be mostly stable, but some breaking changes may occur as the SDK is still in early development. We strongly recommend pinning the version before the first major release.

## Installation

Every service is a standalone package, so you only install the ones you actually use. Packages are published under the `capo-` prefix:

```bash
uv add capo-ec2                        # Amazon EC2 (also covers Amazon VPC)
uv add capo-s3                         # Amazon S3
uv add capo-iam                        # AWS IAM
uv add capo-rds                        # Amazon RDS
uv add capo-lambda                     # AWS Lambda
uv add capo-cloudwatch                 # Amazon CloudWatch
uv add capo-elastic-load-balancing     # Elastic Load Balancing (ELB)
uv add capo-route-53                   # Amazon Route 53
uv add capo-cloudfront                 # Amazon CloudFront
```

Note that Amazon VPC has no separate package — its API is part of EC2, so `capo-ec2` covers it.

## Where to next

<div class="grid cards" markdown>

-   :lucide-play: **[Usage](usage.md)**

    Async and sync clients, typed inputs and outputs, error handling.

-   :lucide-key-round: **[Authentication](authentication.md)**

    Environment variables, profiles, SSO, AssumeRole, web identity.

-   :lucide-waves: **[Streaming](streaming.md)**

    Streaming uploads and downloads, retryable bodies, event streams.

-   :lucide-repeat: **[Waiters, pagination, presigning](operations.md)**

    The `wait_until_*`, `iter_*` and `presigned_*` methods.

-   :lucide-scale: **[capo vs AWS SDK v4 vs boto3](comparison.md)**

    What each SDK gives you today, with install sizes and code samples.

-   :lucide-boxes: **[Services](services.md)**

    One package and one API reference site per AWS service.

</div>
