# capo-secrets-manager: typed, async Python SDK for AWS Secrets Manager

`capo-secrets-manager` is a typed Python SDK for AWS Secrets Manager. `AsyncSecretsManagerClient` works with asyncio and trio, and `SecretsManagerClient` has the same methods for sync code. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

Every call that works on one secret takes its `secret_id` first: the secret's name, such as `prod/app/db`, or its ARN.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/secrets-manager/](https://capo-sdk.dev/services/secrets-manager/)

## Install capo-secrets-manager

```
pip install capo-secrets-manager
```

## Get a secret value in Python

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # The current version of the secret. A secret holds a string or bytes,
        # so the response has secret_string or secret_binary
        response = await secrets_manager.get_secret_value("prod/app/api-key")
        if "secret_string" in response:
            api_key = response["secret_string"]
```

```python
from capo_secrets_manager import SecretsManagerClient


def main():
    with SecretsManagerClient(region="us-east-1") as secrets_manager:
        # The sync client: the same methods, without async and await
        response = secrets_manager.get_secret_value("prod/app/api-key")
        if "secret_string" in response:
            api_key = response["secret_string"]
```

## Read database credentials from a JSON secret

```python
import json

from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # Database credentials are kept as a JSON string, the way the console
        # stores them: {"username": ..., "password": ..., "host": ..., "port": ...}
        response = await secrets_manager.get_secret_value("prod/app/db")
        if "secret_string" in response:
            db = json.loads(response["secret_string"])
            print(db["username"], db["host"], db["port"])
```

## Create a secret with a generated password

```python
import json

from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # A random password from Secrets Manager, without punctuation that
        # would need escaping in a connection string
        generated = await secrets_manager.get_random_password(password_length=32, exclude_punctuation=True)
        password = generated.get("random_password", "")

        # The name is how you look the secret up later; slashes in it let IAM
        # policies match a whole path such as prod/*
        response = await secrets_manager.create_secret(
            "prod/app/db",
            description="Credentials of the app database",
            secret_string=json.dumps({"username": "app", "password": password}),
            tags=[{"key": "team", "value": "payments"}],
        )
        print(response.get("arn"))
```

## Update a secret value

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # A new version: it becomes AWSCURRENT, and the version before it AWSPREVIOUS
        response = await secrets_manager.put_secret_value("prod/app/api-key", secret_string="new-key")
        print(response.get("version_id"), response.get("version_stages"))

        # update_secret changes the description or KMS key as well, and makes a
        # new version only when it is given a value
        await secrets_manager.update_secret("prod/app/api-key", description="Key of the billing API")
```

## Store and read a binary secret

```python
import os

from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # secret_binary takes and returns bytes; the base64 encoding of the wire
        # format is done for you
        await secrets_manager.create_secret("prod/app/signing-key", secret_binary=os.urandom(32))

        response = await secrets_manager.get_secret_value("prod/app/signing-key")
        if "secret_binary" in response:
            key: bytes = response["secret_binary"]
```

## Get the previous version of a secret (AWSCURRENT and AWSPREVIOUS)

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # A get reads the AWSCURRENT version unless you name a staging label or a
        # version_id. AWSPREVIOUS is the version before the last update or rotation
        previous = await secrets_manager.get_secret_value("prod/app/api-key", version_stage="AWSPREVIOUS")

        # Every version and its staging labels, page by page
        async for page in secrets_manager.iter_list_secret_version_ids("prod/app/api-key"):
            for version in page.get("versions", []):
                print(version.get("version_id"), version.get("version_stages"))

        # Roll back: move AWSCURRENT to the previous version. Secrets Manager then
        # moves AWSPREVIOUS to the version AWSCURRENT left
        secret = await secrets_manager.describe_secret("prod/app/api-key")
        stages = secret.get("version_ids_to_stages", {})
        current = next(v for v, labels in stages.items() if "AWSCURRENT" in labels)
        before = next(v for v, labels in stages.items() if "AWSPREVIOUS" in labels)
        await secrets_manager.update_secret_version_stage(
            "prod/app/api-key",
            version_stage="AWSCURRENT",
            move_to_version_id=before,
            remove_from_version_id=current,
        )
```

## List secrets and filter them by name or tag

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # iter_list_secrets yields one page after another until there are none.
        # A filter matches the start of a value: every secret under prod/
        async for page in secrets_manager.iter_list_secrets(filters=[{"key": "name", "values": ["prod/"]}]):
            for secret in page.get("secret_list", []):
                print(secret.get("name"), secret.get("last_changed_date"))

        # Secrets that have a team tag, newest first
        async for page in secrets_manager.iter_list_secrets(
            filters=[{"key": "tag-key", "values": ["team"]}],
            sort_by="created-date",
            sort_order="desc",
        ):
            for secret in page.get("secret_list", []):
                print(secret.get("name"))
```

## Get several secret values in one call

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # Up to 20 secrets by name or ARN. A secret that can't be read is in
        # errors, and the call itself still succeeds
        response = await secrets_manager.batch_get_secret_value(
            secret_id_list=["prod/app/db", "prod/app/api-key"],
        )
        for secret in response.get("secret_values", []):
            print(secret.get("name"), secret.get("secret_string"))
        for error in response.get("errors", []):
            print(error.get("secret_id"), error.get("error_code"), error.get("message"))

        # Or every secret a filter matches, page by page
        async for page in secrets_manager.iter_batch_get_secret_value(
            filters=[{"key": "name", "values": ["prod/"]}],
        ):
            for secret in page.get("secret_values", []):
                print(secret.get("name"))
```

## Delete and restore a secret

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # The secret is deleted after a recovery window of 7 to 30 days, 30 if you
        # don't say; until then it can't be read, and restore_secret brings it back
        response = await secrets_manager.delete_secret("prod/app/api-key", recovery_window_in_days=7)
        print("deleted on", response.get("deletion_date"))
        await secrets_manager.restore_secret("prod/app/api-key")

        # Delete at once, with no way back
        await secrets_manager.delete_secret("dev/app/api-key", force_delete_without_recovery=True)
```

## Rotate a secret

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # A Lambda function writes the new value; Secrets Manager calls it every
        # 30 days, and once right away
        await secrets_manager.rotate_secret(
            "prod/app/db",
            rotation_lambda_arn="arn:aws:lambda:us-east-1:123456789012:function:rotate-db",
            rotation_rules={"automatically_after_days": 30},
        )

        # Rotate again now, on the schedule the secret already has
        await secrets_manager.rotate_secret("prod/app/db")
```

## Use Secrets Manager locally with LocalStack

[LocalStack](https://hub.docker.com/r/localstack/localstack) runs in Docker:

```
docker run -p 4566:4566 localstack/localstack
```

```python
from capo_secrets_manager import AsyncSecretsManagerClient, Credentials


async def main():
    async with AsyncSecretsManagerClient(
        region="us-east-1",
        endpoint="http://localhost:4566",
        # LocalStack takes any credentials
        credentials=Credentials(access_key="test", secret_key="test"),
    ) as secrets_manager:
        await secrets_manager.create_secret("dev/app/api-key", secret_string="local-key")
        response = await secrets_manager.get_secret_value("dev/app/api-key")
        print(response.get("secret_string"))
```

## Handle Secrets Manager errors

```python
from capo_secrets_manager import AsyncSecretsManagerClient
from capo_secrets_manager.errors import (
    InvalidRequestException,
    ResourceExistsException,
    ResourceNotFoundException,
    ServiceError,
)


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # An error the API describes has its own class
        try:
            await secrets_manager.get_secret_value("prod/app/no-such-secret")
        except ResourceNotFoundException as e:
            print(e.code, e.message)
        # The secret can't be read as it is now, such as while it is scheduled for deletion
        except InvalidRequestException as e:
            print(e.code, e.message)
        # Any error Secrets Manager returns; one without a class of its own is an UnknownServiceError
        except ServiceError as e:
            print(e.code, e.message)

        # Create the secret, or give it a new value if it exists
        try:
            await secrets_manager.create_secret("prod/app/api-key", secret_string="new-key")
        except ResourceExistsException:
            await secrets_manager.put_secret_value("prod/app/api-key", secret_string="new-key")
```

## Configure Secrets Manager retries

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1", retry_max_attempts=5) as secrets_manager:
        # Throttling, server errors and network failures are retried. Every call
        # of this client gets five attempts instead of the default three
        await secrets_manager.get_secret_value("prod/app/api-key")
```

```python
from capo_secrets_manager import AsyncSecretsManagerClient


async def main():
    async with AsyncSecretsManagerClient(region="us-east-1") as secrets_manager:
        # No retries for this call
        await secrets_manager.get_secret_value(
            "prod/app/api-key",
            config_overrides={"retry_max_attempts": 1},
        )
```
