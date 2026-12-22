---
description: "Give Claude Code, Codex and other coding agents a skill that looks up capo clients in the packages you have installed and knows how to use the helpers."
---

## What it does

A coding agent that writes capo code has to know the exact method names, argument types and return fields of the service it calls. The `capo` skill gives it two things:

- **A lookup** in the packages installed in your project, so it reads the version you actually run and does not guess from memory.
- **Guides for the helpers** that are not plain AWS operations, such as the S3 transfer manager or DynamoDB marshalling. The agent opens a guide only when the task needs it.

The lookup is a small script, `op_doc.py`, that the agent runs. It uses the Python standard library only and makes no AWS requests.

## Install

### Claude Code

Add this repository as a plugin marketplace, then install the plugin:

```
/plugin marketplace add kap-sh/capo
/plugin install capo@capo
```

### Codex and other agents

The [skills](https://github.com/vercel-labs/skills) installer copies the skill into the folder your agent reads. Run it in your project:

```bash
npx skills add kap-sh/capo --skill capo
```

It asks which agents to install for. Add `-g` to install for every project of yours.

### By hand

The skill is the [`skills/capo`](https://github.com/kap-sh/capo/tree/main/skills/capo) folder of the repository. Copy it into the skills folder of your agent, such as `.claude/skills/capo` for Claude Code or `.agents/skills/capo` for Codex.

## Use it

Ask about a capo service as you would ask a colleague:

- "What does `send_message` in capo-sqs return?"
- "Which errors can `get_item` raise?"
- "Upload this folder to S3 with capo and show progress."
- "Let the browser upload images of up to 1 MB straight to this bucket."
- "Connect to our Aurora DSQL cluster with an IAM token."

The agent runs the script with your project's Python, the one that has the `capo-*` packages installed. If a package is missing, the script says so and names the interpreter it ran with.

## Helper guides

The first two requests above are answered by the lookup. The last three use helpers that capo adds on top of the AWS operations, and for those the skill carries a guide each:

| Task | Package | The guide covers |
| --- | --- | --- |
| Upload, download or copy files and directories | `capo-s3` | The transfer manager: its settings, progress, resuming an upload or download, directory transfers |
| Share an object or accept a browser upload | `capo-s3` | Presigned URLs, presigned POST forms and their policy conditions |
| Read and write DynamoDB items as plain Python values | `capo-dynamodb` | `marshal_item` and `unmarshal_item`, expression values, how Python types map and which ones fail |
| Log in to a database with IAM | `capo-rds`, `capo-dsql` | Tokens for RDS, Aurora and Aurora DSQL, and keeping a connection pool authenticated |
| Play speech without credentials | `capo-polly` | Presigned speech URLs |
| Write or edit an IAM policy | `capo-iam-policy-builder` | Identity, trust and bucket policies as typed dicts, and what changes when a policy is read back |

Each guide is a short file inside the skill. It is not loaded until a task calls for it, so the skill stays small in the agent's context.

## What the agent sees

Each lookup is small, and the agent asks again to go deeper. An overview of one operation:

```
$ python op_doc.py sqs send_message
SQSClient.send_message
Call: plain call
Delivers a message to the specified queue.

Args:
  queue_url: String = str, required
  message_body: String = str, required
  *  (keyword-only below)
  delay_seconds: NullableInteger | None = int | None, optional
  message_attributes: MessageBodyAttributeMap | None = dict[str, MessageAttributeValue] | None, optional
  ...

Returns: SendMessageResult
Raises: InvalidAddress, InvalidMessageContents, ..., UnknownServiceError
```

The `Call` line says how to use the method: `plain call` or `await`, `with` or `async with` for a streamed response such as `get_object`, `for` or `async for` for a paginator.

One type:

```
$ python op_doc.py sqs --type MessageAttributeValue
capo_sqs.types.message_attribute_value.MessageAttributeValue

MessageAttributeValue:
  string_value: NotRequired[String] = str
  binary_value: NotRequired[Binary] = bytes
  string_list_values: NotRequired[StringList] = list[str]
  binary_list_values: NotRequired[BinaryList] = list[bytes]
  data_type: String = str
```

You can run the script yourself the same way:

| Arguments | Prints |
| --- | --- |
| (none) | The capo packages this Python can import |
| `sqs` | The client's methods |
| `sqs send_message` | How to call it, summary, arguments, return type and error names |
| `sqs send_message --arg delay_seconds` | One argument and its documentation |
| `sqs send_message --returns` | The return type and its fields |
| `sqs send_message --raises` | The documented errors |
| `sqs --type MessageAttributeValue` | A structure, union, enum or alias |
| `s3 --type Tag --field key` | One field's type and documentation |

Add `--async` to look at the async client.
