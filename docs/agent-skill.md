---
description: "Give Claude Code, Codex and other coding agents a skill that looks up capo's clients, arguments and types from the packages you have installed."
---

## What it does

A coding agent that writes capo code has to know the exact method names, argument types and return fields of the service it calls. The `capo` skill gives it a way to look them up in the packages installed in your project, so it reads the version you actually run and does not guess from memory.

The skill has two parts: instructions for the agent, and a small script, `op_doc.py`, that the agent runs. The script uses the Python standard library only and makes no AWS requests.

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

- "Upload this file to S3 with capo."
- "What does `send_message` in capo-sqs return?"
- "Which errors can `get_item` raise?"

The agent runs the script with your project's Python, the one that has the `capo-*` packages installed. If a package is missing, the script says so and names the interpreter it ran with.

## What the agent sees

Each lookup is small, and the agent asks again to go deeper. An overview of one operation:

```
$ python op_doc.py sqs send_message
SQSClient.send_message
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
| (none) | The capo services installed in this Python |
| `sqs` | The client's methods |
| `sqs send_message` | Summary, arguments, return type and error names |
| `sqs send_message --arg delay_seconds` | One argument and its documentation |
| `sqs send_message --returns` | The return type and its fields |
| `sqs send_message --raises` | The documented errors |
| `sqs --type MessageAttributeValue` | A structure, union, enum or alias |

Add `--async` to look at the async client.
