---
description: "How a client finds credentials: the default chain, static keys, profiles, SSO, AssumeRole and web identity."
---

A client signs its requests with AWS credentials. Created with no arguments, it finds them the way the AWS CLI and the other AWS SDKs do, when the first operation runs:

```python
from capo_s3 import AsyncS3Client

async with AsyncS3Client() as s3:
    await s3.list_buckets()
```

## Where credentials come from

The default chain tries these sources in order and uses the first one that is set up:

| | Source | Set up with | Needs the `sso` extra |
| --- | --- | --- | --- |
| 1 | [Environment variables](#environment-variables) | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN` | |
| 2 | [Assume role](#assume-role) | `role_arn` with `source_profile` or `credential_source` in the profile | yes |
| 3 | [Web identity](#web-identity) | `AWS_WEB_IDENTITY_TOKEN_FILE` and `AWS_ROLE_ARN`, or the same settings in the profile | yes |
| 4 | [IAM Identity Center (SSO)](#iam-identity-center-sso) | `sso_*` settings in the profile, after `aws sso login` | yes |
| 5 | [Keys in the profile](#shared-config-and-credentials-files) | `aws_access_key_id` and `aws_secret_access_key` in `~/.aws/credentials` or `~/.aws/config` | |
| 6 | [External process](#external-process) | `credential_process` in the profile | |
| 7 | [Container endpoint](#container-and-instance-metadata) | `AWS_CONTAINER_CREDENTIALS_*`, set by ECS and EKS Pod Identity | |
| 8 | [Instance metadata](#container-and-instance-metadata) | the EC2 instance's IAM role | |

The `sso` extra installs the clients these sources call:

```bash
uv add "capo-s3[sso]"
```

A source that isn't set up is skipped. A source that is set up but fails, such as an SSO profile whose login expired, stops the chain with an [error](#errors) rather than falling through to the next one.

The profile is `default`, or the one named by `AWS_PROFILE` (or `AWS_DEFAULT_PROFILE`). The files are `~/.aws/config` and `~/.aws/credentials`, or the paths in `AWS_CONFIG_FILE` and `AWS_SHARED_CREDENTIALS_FILE`. As in the AWS CLI, keys in `~/.aws/config` come after a `credential_process` in the same profile; keys in `~/.aws/credentials` come before it.

## Credential sources

### Environment variables

```bash
export AWS_ACCESS_KEY_ID=AKIA...
export AWS_SECRET_ACCESS_KEY=...
export AWS_SESSION_TOKEN=...   # only for temporary credentials
```

### Shared config and credentials files

Keys in a profile, the way `aws configure` writes them:

```ini
# ~/.aws/credentials
[default]
aws_access_key_id = AKIA...
aws_secret_access_key = ...

[dev]
aws_access_key_id = AKIA...
aws_secret_access_key = ...
```

Choose the profile for the whole chain with the environment:

```bash
AWS_PROFILE=dev python app.py
```

### Assume role

A profile with `role_arn` gets temporary credentials for that role from STS `AssumeRole`:

```ini
[profile dev]
role_arn = arn:aws:iam::123456789012:role/Developer
source_profile = base
region = eu-central-1

[profile base]
aws_access_key_id = AKIA...
aws_secret_access_key = ...
```

The credentials for the `AssumeRole` call come from one of:

- `source_profile`: another profile, which can hold keys, an SSO login, a `credential_process` or another role (role chaining).
- `credential_source`: `Environment`, `Ec2InstanceMetadata` or `EcsContainer`.

`external_id`, `role_session_name` and `duration_seconds` in the profile are passed to STS. STS is called in the client's region, then `AWS_REGION`, then the profile's `region`. Profiles with `mfa_serial` are not supported.

### Web identity

On EKS with IAM roles for service accounts (IRSA), and other OIDC setups, a token file and a role are set in the environment, and the client exchanges the token for credentials through STS `AssumeRoleWithWebIdentity`:

```bash
AWS_WEB_IDENTITY_TOKEN_FILE=/var/run/secrets/eks.amazonaws.com/serviceaccount/token
AWS_ROLE_ARN=arn:aws:iam::123456789012:role/app
AWS_ROLE_SESSION_NAME=app   # optional
```

EKS sets these for you. The profile settings `web_identity_token_file`, `role_arn` and `role_session_name` work too.

### IAM Identity Center (SSO)

```ini
[profile dev]
sso_session = my-sso
sso_account_id = 123456789012
sso_role_name = Developer

[sso-session my-sso]
sso_start_url = https://my-company.awsapps.com/start
sso_region = us-east-1
```

Log in with the AWS CLI first:

```bash
aws sso login --profile dev
```

The client reads the token the CLI cached under `~/.aws/sso/cache`, refreshes it when it is about to expire, and exchanges it for the role's credentials. The older form, with `sso_start_url` and `sso_region` in the profile itself, works too.

### External process

`credential_process` runs a command that prints credentials, which is how helpers such as `aws-vault` and `aws-sso-cli` hand them out:

```ini
[profile dev]
credential_process = /usr/local/bin/credentials-helper --account dev
```

The command runs through the shell and must print JSON in the format the AWS SDKs define. `SessionToken` and `Expiration` are optional:

```json
{"Version": 1, "AccessKeyId": "ASIA...", "SecretAccessKey": "...", "SessionToken": "...", "Expiration": "2026-12-13T12:00:00Z"}
```

It has 60 seconds to finish; `ProcessCredentialsProvider(timeout=...)` changes that.

### Container and instance metadata

On ECS, the agent sets `AWS_CONTAINER_CREDENTIALS_RELATIVE_URI`. On EKS with Pod Identity, the agent sets `AWS_CONTAINER_CREDENTIALS_FULL_URI` and `AWS_CONTAINER_AUTHORIZATION_TOKEN_FILE`. The client fetches the task's or the pod's role credentials from that endpoint.

On EC2, the client reads the instance role's credentials from the instance metadata service, with IMDSv2 only. Set `AWS_EC2_METADATA_DISABLED=true` to skip this step.

## Choosing credentials in code

### Static keys

```python
AsyncS3Client(credentials={"access_key": "AKIA...", "secret_key": "..."})
AsyncS3Client(credentials={"access_key": "ASIA...", "secret_key": "...", "session_token": "..."})
```

> **Warning**
> Don't write keys into source code. Read them from a secret store, or let the default chain find them.

### One source

Pass a provider to use one source instead of the whole chain:

```python
from zapros import AsyncClient

from capo_s3 import (
    AssumeRoleCredentialsProvider,
    AsyncS3Client,
    ProfileCredentialsProvider,
    SsoCredentialsProvider,
)

AsyncS3Client(credentials_provider=ProfileCredentialsProvider(profile="dev"))
AsyncS3Client(credentials_provider=SsoCredentialsProvider(AsyncClient(), profile="dev"))
AsyncS3Client(credentials_provider=AssumeRoleCredentialsProvider(AsyncClient(), profile="dev"))
```

| Provider | Source |
| --- | --- |
| `EnvCredentialsProvider()` | [Environment variables](#environment-variables) |
| `ProfileCredentialsProvider(profile=None)` | [Keys in the profile](#shared-config-and-credentials-files) |
| `AssumeRoleCredentialsProvider(client, profile=None)` | [Assume role](#assume-role) |
| `WebIdentityCredentialsProvider(client, profile=None)` | [Web identity](#web-identity) |
| `SsoCredentialsProvider(client, profile=None)` | [IAM Identity Center (SSO)](#iam-identity-center-sso) |
| `ProcessCredentialsProvider(profile=None, timeout=60.0)` | [External process](#external-process) |
| `StaticAwsCredentialsProvider(credentials)` | Fixed keys, the same as `credentials=` |

Providers that call AWS take a [zapros](https://zapros.dev) client: `AsyncClient()` for `Async*` clients, `Client()` for sync ones. With no `profile`, a provider uses the active profile.

### Per call

```python
await s3.get_object(
    "bucket", "key", config_overrides={"credentials_provider": ProfileCredentialsProvider(profile="other")}
)
```

### Your own chain

```python
from zapros import AsyncClient

from capo_s3 import (
    AsyncS3Client,
    CachedProvider,
    ChainedProvider,
    EnvCredentialsProvider,
    WebIdentityCredentialsProvider,
)

chain = ChainedProvider(EnvCredentialsProvider(), WebIdentityCredentialsProvider(AsyncClient()))
AsyncS3Client(credentials_provider=CachedProvider(chain))
```

`ChainedProvider` moves on to the next provider when one raises `IdentityNotFound`, and stops at any other error.

### Your own provider

```python
from datetime import datetime, timedelta, timezone

from capo_s3 import AsyncS3Client, CachedProvider, Credentials, CredentialsProvider


class VaultCredentials(CredentialsProvider):
    def resolve_identity(self) -> Credentials:
        lease = vault.read("aws/creds/app")
        return {
            "access_key": lease["access_key"],
            "secret_key": lease["secret_key"],
            "session_token": lease["security_token"],
            "expiration": datetime.now(timezone.utc) + timedelta(seconds=lease["lease_duration"]),
        }

    # optional: override `aresolve_identity` to do async I/O; the default calls `resolve_identity`


AsyncS3Client(credentials_provider=CachedProvider(VaultCredentials()))
```

Raise `IdentityNotFound` when your source isn't set up, so a chain moves on.

## Credential caching

A provider is asked for credentials on every request. `CachedProvider` keeps what its provider returned until 60 seconds before `expiration`, then asks again; credentials without `expiration` are kept for good. The default chain is already cached, so wrap only providers you pass yourself, and only when they do I/O.

To share one login across clients of different services, resolve the credentials once and pass them to each. Every package exports the same providers and the same `Credentials` shape:

```python
from zapros import AsyncClient

from capo_s3 import AsyncS3Client, SsoCredentialsProvider
from capo_sts import AsyncSTSClient

credentials = await SsoCredentialsProvider(AsyncClient()).aresolve_identity()

async with AsyncS3Client(credentials=credentials) as s3, AsyncSTSClient(credentials=credentials) as sts:
    print(await sts.get_caller_identity())
    print(await s3.list_buckets())
```

These are a snapshot: they are not refreshed, so once they expire requests fail. In a long-running process, give each client a provider instead.

## Anonymous requests

Public resources, such as an S3 bucket open to everyone, need no credentials. `anonymous=True` sends requests unsigned and skips the chain:

```python
async with AsyncS3Client(region="us-east-1", anonymous=True) as s3:
    await s3.list_objects_v2("a-public-bucket")

# or for one call
await s3.get_object("a-public-bucket", "key", config_overrides={"anonymous": True})
```

## Errors

Credentials are resolved when an operation runs, so these are raised from the operation call. Every package exports them:

| Exception | Raised when |
| --- | --- |
| `IdentityNotFound` | No source in the chain is set up. The message says why each one was skipped. |
| `SSOError` | An SSO profile is incomplete, has no cached login, or its login has expired or was rejected. Run `aws sso login`. |
| `AssumeRoleError` | A role profile can't be used: it has both `source_profile` and `credential_source`, an unknown `credential_source`, a `source_profile` loop, `mfa_serial`, no region for STS, or a web identity token file that doesn't exist. |
| `CredentialProcessError` | `credential_process` exits with an error, runs out of time, or prints something other than the expected JSON. |
| `MissingDependencyError` | The source needs the `sso` extra, which isn't installed. |

An error from the STS call itself, such as `AccessDenied` for a role you may not assume, is raised as the STS client's error.

```python
from capo_s3 import IdentityNotFound, SSOError

try:
    await s3.list_buckets()
except IdentityNotFound as e:
    print(e)  # no provider succeeded: EnvCredentialsProvider: AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY unset; ...
except SSOError:
    ...  # run `aws sso login`
```
