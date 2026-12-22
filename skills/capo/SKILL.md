---
name: capo
description: >-
  Use when installing Capo, the community AWS SDK for Python, or writing,
  reviewing or explaining Python code that imports capo_* packages. Look up
  sync and async client methods, arguments, return fields, types, documented
  errors, paginators and waiters. Covers S3 transfers and presigning, DynamoDB
  marshalling, RDS and Aurora DSQL IAM tokens, Polly speech URLs and IAM
  policy documents.
---

# Capo

Use the Capo version the project runs. Start with the smallest lookup
that answers the question. Stop when you have the answer. For a helper,
read the matching guide before writing code.

## Choose and install a package

Capo has one client package per AWS service. Use the lowercase, hyphenated
name from the [service list](https://capo-sdk.dev/services/) for lookups.
Replace hyphens with underscores in Python imports.

| | `s3` | `route-53` |
| --- | --- | --- |
| Install | `capo-s3` | `capo-route-53` |
| Import | `capo_s3` | `capo_route_53` |
| Sync client | `S3Client` | `Route53Client` |
| Async client | `AsyncS3Client` | `AsyncRoute53Client` |

Use Python 3.11+ for these guides. Check each package's Python requirement
when targeting an older interpreter. Install only the services the code
needs. Choose the command for the project's package manager.

```sh
python -m pip install capo-s3 capo-sqs
uv add capo-s3 capo-sqs
```

For IAM Identity Center (SSO), assume-role or web-identity credentials, use
the `sso` extra where available, for example `'capo-s3[sso]'`. For a docs-only
question, reuse an environment that already has the relevant version.

## Helper guides

Open only the guide relevant to the task. Paths are relative to this file.
Check that the target version has the helper before using it. Look up client
methods with `op_doc.py`. For transfer managers, conversion functions and the
policy builder, use the guide and inspect the imported object if needed.

| Task | Package | Guide |
| --- | --- | --- |
| Upload, download or copy files, transfer directories, track progress or resume | `capo-s3` | [Transfer manager](references/s3-transfer-manager.md) |
| Share an S3 URL or create a browser upload form | `capo-s3` | [Presigned URLs and POST](references/s3-presigning.md) |
| Convert Python values, items, keys or expression values to and from DynamoDB | `capo-dynamodb` | [Attribute values](references/dynamodb-attribute-values.md) |
| Generate IAM database tokens for RDS, Aurora or Aurora DSQL | `capo-rds`, `capo-dsql` | [Database authentication](references/database-auth-tokens.md) |
| Generate a temporary speech playback URL | `capo-polly` | [Presigned speech](references/polly-presigned-speech.md) |
| Build, parse or edit identity, trust or resource policies | `capo-iam-policy-builder` | [IAM policy documents](references/iam-policy-builder.md) |

## Look up a client or type

`op_doc.py` imports the service using the selected interpreter. It needs
only the standard library and the service's dependencies. No AWS credentials
or requests are needed.

Run from the project environment. Replace `python` with `.venv/bin/python`,
`uv run python` or `poetry run python` as appropriate. Claude Code expands
the skill directory in these commands. In other hosts, use the absolute path
to `op_doc.py` next to this file.

```sh
python "${CLAUDE_SKILL_DIR}/op_doc.py" sqs send_message
python "${CLAUDE_SKILL_DIR}/op_doc.py" s3 get_object --async --returns
python "${CLAUDE_SKILL_DIR}/op_doc.py" sqs --type MessageAttributeValue --field string_value
```

For unreleased code, run from the Capo repository root with the service's
`src` on `PYTHONPATH`. With uv in this checkout, use `uv run --no-sync python`
to preserve manually installed packages.

```sh
PYTHONPATH=services/s3/src .venv/bin/python "${CLAUDE_SKILL_DIR}/op_doc.py" s3 put_object --async --arg body
```

### Choose one lookup

Use snake_case method names. Add `--async` to inspect the async client.
Type lookups are shared. For a missing method, check the interpreter and
import path shown in the error. A checkout can differ from a release.

| Arguments after `op_doc.py` | Result |
| --- | --- |
| None | Interpreter and available Capo packages, including those on `PYTHONPATH` |
| `sqs` | Client name and public methods defined on it |
| `sqs send_message` | Call style, short summary, parameters, return type and documented errors |
| `sqs send_message --arg delay_seconds` | One parameter, its documentation and immediate fields |
| `s3 put_object --async --arg body` | Accepted async upload inputs |
| `sqs send_message --returns` | Call style, return annotation and immediate fields |
| `sqs send_message --raises` | Documented error paths and descriptions |
| `sqs --type MessageAttributeValue` | Structure fields, union members, enum values or alias target |
| `s3 --type Tag --field key` | One field's type and documentation when source is available |
| `sqs send_message --description` | Full description, including notices and restrictions |
| `sqs send_message --full` | Entire docstring including examples. Use sparingly |

### Use the result

- Follow the signature when generated examples disagree. Parameters below
  `*` are keyword-only. Use `--arg config_overrides` for the option omitted
  from the overview. For a small S3 upload, pass `body=b"hello"`. Use the
  transfer manager for a file path.
- Follow `Call` even when the return annotation says `AsyncGenerator`.
  On `AsyncS3Client`, use `await` for `put_object` and `wait_until_bucket_exists`,
  `async with` for `get_object` and `async for` for `iter_list_objects_v2`.
  Read the body inside its context. The paginator yields pages.
- `required` and `optional` describe the Python call. Check `--arg` and
  `--description` for conditional requirements, limits and AWS defaults.
  A Python default of `None` doesn't establish a service default.
- In `MessageBodyAttributeMap = dict[str, MessageAttributeValue]`, the right
  side shows what to pass. Follow nested names with `--type`. A `NotRequired`
  key may be omitted. Pass `None` only if the value type allows it.
- `--type` accepts a short name or a full path like `capo_s3.types.tag.Tag`.
  Use it on an alias to expand `Literal[...]`. Preserve each value exactly.
  Builtins and classes outside the service's `types` package aren't indexed.
- Report `--raises` as documented exceptions. Other errors can propagate.
  For paginators, check the underlying operation too. Argument docs can
  explain conditional failures, as in `s3 put_object --arg if_none_match`
  for HTTP 409 and 412. Never infer a Python exception class from a status.
- Summarize Smithy HTML as readable Markdown. Keep relevant warnings and
  restrictions. Show raw text only on request.
