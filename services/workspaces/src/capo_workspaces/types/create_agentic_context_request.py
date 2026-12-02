"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateAgenticContextRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_body
    import capo_workspaces.types.agentic_context_description
    import capo_workspaces.types.agentic_context_name
    import capo_workspaces.types.agentic_context_target_file_path
    import capo_workspaces.types.agentic_context_type
    import capo_workspaces.types.idempotency_token
    import capo_workspaces.types.tag_list


class CreateAgenticContextRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_workspaces.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another context.</p> <p>If you reuse the token with different parameters, the operation returns <code>ValidationException</code>. If you deleted the context created with this token, the operation returns <code>ResourceNotFoundException</code>.</p>"""
    name: "capo_workspaces.types.agentic_context_name.AgenticContextName"
    """<p>The name of the context.</p>"""
    description: NotRequired[
        "capo_workspaces.types.agentic_context_description.AgenticContextDescription"
    ]
    """<p>The description of the context.</p>"""
    context_type: "capo_workspaces.types.agentic_context_type.AgenticContextType"
    """<p>The type of the context. Valid values:</p> <ul> <li> <p> <code>STEERING</code> – Guidance that shapes how the agent behaves.</p> </li> <li> <p> <code>SKILL</code> – A reusable capability that the agent can use.</p> </li> <li> <p> <code>WORKFLOW</code> – A multi-step procedure that the agent follows.</p> </li> </ul>"""
    target_file_path: "capo_workspaces.types.agentic_context_target_file_path.AgenticContextTargetFilePath"
    """<p>The name of the Markdown file that the context is written to on the WorkSpace, for example <code>code-review.md</code>. This is a file name, not a path. It can contain letters, digits, periods (.), underscores (_), and hyphens (-), can be 1–255 characters long, and can't be <code>.</code> or <code>..</code>.</p>"""
    context_body: NotRequired[
        "capo_workspaces.types.agentic_context_body.AgenticContextBody"
    ]
    """<p>The Markdown content of the context, up to 1 MiB of UTF-8 text. Currently, you must specify this field.</p>"""
    tags: NotRequired["capo_workspaces.types.tag_list.TagList"]
    """<p>The tags to add to the context. Each tag key can appear only once.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateAgenticContextRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_workspaces.types.agentic_context_type

    out["ContextType"] = (
        capo_workspaces.types.agentic_context_type.serialize_aws_json_1_1(
            value["context_type"]
        )
    )
    out["TargetFilePath"] = value["target_file_path"]
    if "context_body" in value:
        out["ContextBody"] = value["context_body"]
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateAgenticContextRequest:
    out: CreateAgenticContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ContextType") is not None:
        import capo_workspaces.types.agentic_context_type

        out["context_type"] = (
            capo_workspaces.types.agentic_context_type.deserialize_aws_json_1_1(
                data["ContextType"]
            )
        )
    else:
        import typing

        out["context_type"] = typing.cast(
            "capo_workspaces.types.agentic_context_type.AgenticContextType", ""
        )
    if data.get("TargetFilePath") is not None:
        out["target_file_path"] = data["TargetFilePath"]
    else:
        out["target_file_path"] = ""
    if data.get("ContextBody") is not None:
        out["context_body"] = data["ContextBody"]
    if data.get("Tags") is not None:
        import capo_workspaces.types.tag_list

        out["tags"] = capo_workspaces.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateAgenticContextRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_workspaces.types.agentic_context_type

    out["ContextType"] = capo_workspaces.types.agentic_context_type.serialize_cbor(
        value["context_type"]
    )
    out["TargetFilePath"] = value["target_file_path"]
    if "context_body" in value:
        out["ContextBody"] = value["context_body"]
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateAgenticContextRequest:
    out: CreateAgenticContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ContextType") is not None:
        import capo_workspaces.types.agentic_context_type

        out["context_type"] = (
            capo_workspaces.types.agentic_context_type.deserialize_cbor(
                data["ContextType"]
            )
        )
    else:
        import typing

        out["context_type"] = typing.cast(
            "capo_workspaces.types.agentic_context_type.AgenticContextType", ""
        )
    if data.get("TargetFilePath") is not None:
        out["target_file_path"] = data["TargetFilePath"]
    else:
        out["target_file_path"] = ""
    if data.get("ContextBody") is not None:
        out["context_body"] = data["ContextBody"]
    if data.get("Tags") is not None:
        import capo_workspaces.types.tag_list

        out["tags"] = capo_workspaces.types.tag_list.deserialize_cbor(data["Tags"])
    return out


def redact_sensitive(value: CreateAgenticContextRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "context_body" in value:
        out["context_body"] = "*** Sensitive Data Redacted ***"
    return out
