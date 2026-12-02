"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticContext``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id
    import capo_workspaces.types.agentic_context_name
    import capo_workspaces.types.agentic_context_type
    import capo_workspaces.types.context_file_name


class WorkspaceAgenticContext(TypedDict, closed=True):
    id: "capo_workspaces.types.agentic_context_id.AgenticContextId"
    """<p>The identifier of the context.</p>"""
    name: "capo_workspaces.types.agentic_context_name.AgenticContextName"
    """<p>The name of the context.</p>"""
    context_type: "capo_workspaces.types.agentic_context_type.AgenticContextType"
    """<p>The type of the context. Valid values:</p> <ul> <li> <p> <code>STEERING</code> – Guidance that shapes how the agent behaves.</p> </li> <li> <p> <code>SKILL</code> – A reusable capability that the agent can use.</p> </li> <li> <p> <code>WORKFLOW</code> – A multi-step procedure that the agent follows.</p> </li> </ul>"""
    file_name: "capo_workspaces.types.context_file_name.ContextFileName"
    """<p>The name of the Markdown file that the context is written to on the WorkSpace.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceAgenticContext) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    import capo_workspaces.types.agentic_context_type

    out["ContextType"] = (
        capo_workspaces.types.agentic_context_type.serialize_aws_json_1_1(
            value["context_type"]
        )
    )
    out["FileName"] = value["file_name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> WorkspaceAgenticContext:
    out: WorkspaceAgenticContext = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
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
    if data.get("FileName") is not None:
        out["file_name"] = data["FileName"]
    else:
        out["file_name"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceAgenticContext) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    import capo_workspaces.types.agentic_context_type

    out["ContextType"] = capo_workspaces.types.agentic_context_type.serialize_cbor(
        value["context_type"]
    )
    out["FileName"] = value["file_name"]
    return out


def deserialize_cbor(data: dict) -> WorkspaceAgenticContext:
    out: WorkspaceAgenticContext = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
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
    if data.get("FileName") is not None:
        out["file_name"] = data["FileName"]
    else:
        out["file_name"] = ""
    return out
