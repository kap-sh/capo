"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_body
    import capo_workspaces.types.agentic_context_body_size_bytes
    import capo_workspaces.types.agentic_context_description
    import capo_workspaces.types.agentic_context_id
    import capo_workspaces.types.agentic_context_name
    import capo_workspaces.types.agentic_context_target_file_path
    import capo_workspaces.types.agentic_context_type
    import capo_workspaces.types.timestamp


class AgenticContext(TypedDict, closed=True):
    id: "capo_workspaces.types.agentic_context_id.AgenticContextId"
    """<p>The identifier of the context.</p>"""
    name: "capo_workspaces.types.agentic_context_name.AgenticContextName"
    """<p>The name of the context.</p>"""
    description: NotRequired[
        "capo_workspaces.types.agentic_context_description.AgenticContextDescription"
    ]
    """<p>The description of the context.</p>"""
    context_type: "capo_workspaces.types.agentic_context_type.AgenticContextType"
    """<p>The type of the context. Valid values:</p> <ul> <li> <p> <code>STEERING</code> – Guidance that shapes how the agent behaves.</p> </li> <li> <p> <code>SKILL</code> – A reusable capability that the agent can use.</p> </li> <li> <p> <code>WORKFLOW</code> – A multi-step procedure that the agent follows.</p> </li> </ul>"""
    target_file_path: "capo_workspaces.types.agentic_context_target_file_path.AgenticContextTargetFilePath"
    """<p>The name of the Markdown file that the context is written to on the WorkSpace, for example <code>code-review.md</code>.</p>"""
    context_body: NotRequired[
        "capo_workspaces.types.agentic_context_body.AgenticContextBody"
    ]
    """<p>The Markdown content of the context.</p>"""
    context_body_size_bytes: NotRequired[
        "capo_workspaces.types.agentic_context_body_size_bytes.AgenticContextBodySizeBytes"
    ]
    """<p>The size of the context body, in UTF-8 bytes.</p>"""
    created_at: "capo_workspaces.types.timestamp.Timestamp"
    """<p>The time when the context was created.</p>"""
    updated_at: "capo_workspaces.types.timestamp.Timestamp"
    """<p>The time when the context was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticContext) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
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
    if "context_body_size_bytes" in value:
        out["ContextBodySizeBytes"] = value["context_body_size_bytes"]
    import capo_workspaces.types.timestamp

    out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
        value["created_at"]
    )
    import capo_workspaces.types.timestamp

    out["UpdatedAt"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
        value["updated_at"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticContext:
    out: AgenticContext = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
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
    if data.get("ContextBodySizeBytes") is not None:
        out["context_body_size_bytes"] = data["ContextBodySizeBytes"]
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["updated_at"] = capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticContext) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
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
    if "context_body_size_bytes" in value:
        out["ContextBodySizeBytes"] = value["context_body_size_bytes"]
    import capo_workspaces.types.timestamp

    out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_workspaces.types.timestamp

    out["UpdatedAt"] = capo_workspaces.types.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> AgenticContext:
    out: AgenticContext = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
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
    if data.get("ContextBodySizeBytes") is not None:
        out["context_body_size_bytes"] = data["ContextBodySizeBytes"]
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["updated_at"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def redact_sensitive(value: AgenticContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "context_body" in value:
        out["context_body"] = "*** Sensitive Data Redacted ***"
    return out
