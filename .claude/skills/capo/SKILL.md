---
name: capo
description: Work with Capo, the AWS SDK for Python made of one capo-<service> package per AWS service (capo-s3, capo-sqs, capo-dynamodb). Install a service package, then look up its client methods, arguments, return fields, documented errors and types from the installed code. Use when writing, reviewing or explaining code that imports capo_*, including async clients, paginators and waiters, or when asked how to install or call a Capo service.
---

# Capo

Capo has one package per AWS service. The service name ties everything together:

| | `s3` | `route-53` |
| --- | --- | --- |
| Install | `capo-s3` | `capo-route-53` |
| Import | `capo_s3` | `capo_route_53` |
| Clients | `S3Client`, `AsyncS3Client` | `Route53Client`, `AsyncRoute53Client` |

The service name is lowercase with hyphens. The full list is at https://capo-sdk.dev/services/.

## Install

Install the services the code needs into the project's environment, with the project's own tool:

```sh
pip install capo-s3 capo-sqs
uv add capo-s3 capo-sqs
```

Python 3.11 or newer. Add the `sso` extra, `capo-s3[sso]`, for IAM Identity Center (SSO), assume-role and web-identity credentials.

Do not install a package only to read its documentation when another environment already has it: run the lookup with that environment's Python.

## Look up a client or a type

`op_doc.py` is in the same directory as this file. It reads the installed package and makes no AWS requests. It uses the standard library only.

Run it with the Python of the environment that has the service installed, since it imports `capo_<service>` from there:

```sh
PYTHON /path/to/this/skill/op_doc.py                      # which services this Python has
PYTHON /path/to/this/skill/op_doc.py SERVICE [METHOD] [--async] [OPTION]
PYTHON /path/to/this/skill/op_doc.py SERVICE --type NAME
```

`PYTHON` is that interpreter: `.venv/bin/python`, `uv run python`, `poetry run python`, or `python` in an activated environment. If the script answers that the package is not installed, it names the interpreter it ran with: use another one or install the package.

In a checkout of the Capo repository, where services are not all installed, point Python at the source: `PYTHONPATH=services/s3/src .venv/bin/python ...`. With uv there, use `uv run --no-sync python` to keep manually installed packages.

Use the Python method name in snake_case. Add `--async` for async code. Stream and iterator types can differ.

### Choose the smallest lookup that answers the question

Start directly with the relevant option if you already know the method or type. Stop when you have the answer.

| Arguments after the script path | Information |
| --- | --- |
| (none) | Capo services installed in this Python |
| `sqs` | Public methods defined on the client, including helpers |
| `sqs send_message` | Summary, parameters, return type and documented error names |
| `sqs send_message --arg delay_seconds` | One parameter, its documentation and any immediate structure fields |
| `s3 put_object --async --arg body` | Accepted input types for an async upload |
| `sqs send_message --returns` | Return type and immediate fields |
| `sqs send_message --raises` | Documented exceptions with paths and descriptions |
| `sqs --type MessageAttributeValue` | A structure, union, enum or alias by short or fully qualified name |
| `sqs send_message --description` | Full operation description, including notices and restrictions |
| `sqs send_message --full` | Entire docstring, including any examples. Use sparingly |

### Interpret the output

- Follow the Python signature for accepted types and calling conventions. Generated examples can disagree. For example, use `body=b"hello"` for a small S3 upload. A filename string is not a byte stream.
- In an overview, parameters below `*` must be passed by keyword. The overview omits `config_overrides`. Look it up with `--arg config_overrides` when relevant.
- `required` and `optional` describe the Python call. For conditional AWS requirements, limits, and service defaults, check `--arg` and `--description`. A Python default of `None` does not establish the service default.
- In `message_attributes: MessageBodyAttributeMap | None = dict[str, MessageAttributeValue] | None`, the right side shows the resolved type. Use `--type MessageAttributeValue` for its keys. A `NotRequired` key may be omitted. Passing `None` also requires a nullable value type.
- Use `--type` on a service alias to expand `Literal[...]`. Preserve literal values exactly. A full enum or method list can be large. External classes and Python builtins are outside the service type index.
- For field documentation, use the type's printed path, which is its import path: `capo_s3.types.tag.Tag` is defined in `capo_s3/types/tag.py` of the installed package. Read only the relevant field.
- Report the exceptions listed by `--raises` as documented exceptions. For condition-specific failures, also check the relevant argument. For example, `s3 put_object --arg if_none_match` explains HTTP 409 and 412. Never invent a Python exception class from an HTTP status. For a paginator, check the underlying operation too.
- Summarize Smithy HTML as readable Markdown. Preserve warnings relevant to the user's question. Use raw text only when requested.
