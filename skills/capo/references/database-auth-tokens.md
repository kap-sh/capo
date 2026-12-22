# Database IAM authentication tokens

Choose the client by database and the method by database role.

| Database login | Capo method | Required IAM action | Token lifetime |
| --- | --- | --- | --- |
| RDS or Aurora with IAM authentication | `generate_db_auth_token` | `rds-db:connect` | 15 minutes, fixed |
| Aurora DSQL as `admin` | `generate_db_connect_admin_auth_token` | `dsql:DbConnectAdmin` | 15 minutes by default |
| Aurora DSQL as a custom role | `generate_db_connect_auth_token` | `dsql:DbConnect` | 15 minutes by default |

All three methods take keyword-only arguments and return a `str`. Await them
on async clients. For sync code use `RDSClient` or `DSQLClient` with a sync
driver. Pass the token unchanged as `password` to avoid URL escaping issues.
Never log it.

Use the AWS endpoint hostname without a scheme, port, or path. Sign in the
endpoint's region. If Capo can't resolve a region, it raises `ValueError`.
All methods accept `config_overrides` to change `region` or `credentials_provider`
for one call.

Capo signs locally. Credential providers may contact AWS to obtain or refresh
credentials. The database checks authorization at login.

The PostgreSQL examples use `asyncpg` with verified TLS. Its `ssl="require"`
option alone skips certificate verification. Close each standalone connection
with `await conn.close()` in a `finally` block.

## RDS and Aurora

Use the AWS database endpoint directly, for example
`mydb.123456789012.us-east-1.rds.amazonaws.com`. Custom DNS aliases won't
work for signing. Match the hostname, port, and case-sensitive database username
exactly between the token and the driver. Pass the path to the
[RDS CA bundle](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html)
so the driver verifies the certificate and hostname.

```python
import ssl

import asyncpg
from capo_rds import AsyncRDSClient


async def connect_rds(host: str, region: str, ca_file: str) -> asyncpg.Connection:
    port, user = 5432, "app"
    async with AsyncRDSClient(region=region) as rds:
        token = await rds.generate_db_auth_token(hostname=host, port=port, username=user)

    return await asyncpg.connect(
        host=host, port=port, user=user, database="postgres",
        password=token, ssl=ssl.create_default_context(cafile=ca_file),
    )
```

Enable IAM database authentication on the instance or cluster. Scope
`rds-db:connect` to the database user ARN using the instance or cluster
**resource ID**. Configure the database account once.

- On PostgreSQL, run `GRANT rds_iam TO app` for an existing login.
- On MySQL or MariaDB, create the account with
  `CREATE USER 'app' IDENTIFIED WITH AWSAuthenticationPlugin AS 'RDS'`.

## Aurora DSQL

Use the cluster endpoint, for example `abc123.dsql.us-east-1.on.aws`.
Both methods take `hostname` and optional `expires_in` in seconds (default
`900`). Values outside `1` to `604800` raise `ValueError`. Pass the port and
role name only to the driver. The example uses `ssl=True`, which relies on
the system trust store including
[Amazon Root CA 1](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/configure-root-certificates.html).

```python
import asyncpg
from capo_dsql import AsyncDSQLClient


async def connect_dsql(host: str, region: str, role: str) -> asyncpg.Connection:
    async with AsyncDSQLClient(region=region) as dsql:
        if role == "admin":
            token = await dsql.generate_db_connect_admin_auth_token(hostname=host)
        else:
            token = await dsql.generate_db_connect_auth_token(hostname=host)

    return await asyncpg.connect(
        host=host, port=5432, user=role, database="postgres", password=token, ssl=True,
    )
```

For a custom login, connect as `admin` once and map the database role to
the IAM role that signs the token. Substitute the actual IAM role ARN.

```sql
CREATE ROLE app WITH LOGIN;
AWS IAM GRANT app TO 'arn:aws:iam::123456789012:role/app';
```

Grant the SQL privileges the application needs separately.

## Connection pools

Give `asyncpg` a password function. It calls the function for each new
physical connection. Keep the Capo client open until the pool closes.
For DSQL, use the same pattern with the method for the selected role and
the DSQL TLS settings above.

```python
import ssl
from contextlib import asynccontextmanager

import asyncpg
from capo_rds import AsyncRDSClient


@asynccontextmanager
async def rds_pool(host: str, region: str, ca_file: str):
    port, user = 5432, "app"
    async with AsyncRDSClient(region=region) as rds:
        async def password() -> str:
            return await rds.generate_db_auth_token(hostname=host, port=port, username=user)

        async with asyncpg.create_pool(
            host=host, port=port, user=user, database="postgres",
            password=password, ssl=ssl.create_default_context(cafile=ca_file),
        ) as pool:
            yield pool
```

Pass `password=password`. Calling `await password()` during pool creation
would reuse one token for every new connection. Temporary AWS credentials
must still be valid at login.

Token expiry alone does not end an established session. Aurora DSQL has a
separate **60-minute connection limit**. Recycle DSQL connections before
that limit even when `expires_in` is longer.
