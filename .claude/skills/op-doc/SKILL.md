---
name: op-doc
description: Look up generated Capo AWS client methods, arguments, return fields, documented errors, and service types. Use when writing, reviewing, or explaining Capo calls, including async clients, paginators, and waiters.
---

# Capo operation and type lookup

Run from the Capo repository root. Use the repository environment with the service's dependencies installed. The helper reads local code without calling AWS.

```sh
.venv/bin/python .claude/skills/op-doc/op_doc.py SERVICE [METHOD] [--async] [OPTION]
.venv/bin/python .claude/skills/op-doc/op_doc.py SERVICE --type NAME
```

If using uv, replace `.venv/bin/python` with `uv run --no-sync python`. Keep `--no-sync` to preserve manually installed packages. From another directory, use absolute paths to the interpreter and script.

Use the folder name under `services/` (e.g. `s3`, `sqs`, `route-53`) and the Python method name in snake_case. Add `--async` for async code. Stream and iterator types can differ.

## Choose the smallest lookup that answers the question

Start directly with the relevant option if you already know the method or type. Stop when you have the answer.

| Arguments after the script path | Information |
| --- | --- |
| `sqs` | Public methods defined on the client, including helpers |
| `sqs send_message` | Summary, parameters, return type and documented error names |
| `sqs send_message --arg delay_seconds` | One parameter, its documentation and any immediate structure fields |
| `s3 put_object --async --arg body` | Accepted input types for an async upload |
| `sqs send_message --returns` | Return type and immediate fields |
| `sqs send_message --raises` | Documented exceptions with paths and descriptions |
| `sqs --type MessageAttributeValue` | A structure, union, enum or alias by short or fully qualified name |
| `sqs send_message --description` | Full operation description, including notices and restrictions |
| `sqs send_message --full` | Entire docstring, including any examples. Use sparingly |

## Interpret the output

- Follow the Python signature for accepted types and calling conventions. Generated examples can disagree. For example, use `body=b"hello"` for a small S3 upload. A filename string is not a byte stream.
- In an overview, parameters below `*` must be passed by keyword. The overview omits `config_overrides`. Look it up with `--arg config_overrides` when relevant.
- `required` and `optional` describe the Python call. For conditional AWS requirements, limits, and service defaults, check `--arg` and `--description`. A Python default of `None` does not establish the service default.
- In `message_attributes: MessageBodyAttributeMap | None = dict[str, MessageAttributeValue] | None`, the right side shows the resolved type. Use `--type MessageAttributeValue` for its keys. A `NotRequired` key may be omitted. Passing `None` also requires a nullable value type.
- Use `--type` on a service alias to expand `Literal[...]`. Preserve literal values exactly. A full enum or method list can be large. External classes and Python builtins are outside the service type index.
- For field documentation, use the type's printed path. Remove the final class name, replace dots with slashes and append `.py` under `services/SERVICE/src/`. Read only the relevant field.
- Report the exceptions listed by `--raises` as documented exceptions. For condition-specific failures, also check the relevant argument. For example, `s3 put_object --arg if_none_match` explains HTTP 409 and 412. Never invent a Python exception class from an HTTP status. For a paginator, check the underlying operation too.
- Summarize Smithy HTML as readable Markdown. Preserve warnings relevant to the user's question. Use raw text only when requested.
