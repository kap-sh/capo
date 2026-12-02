"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContextSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_description
    import capo_workspaces.types.agentic_context_id
    import capo_workspaces.types.agentic_context_name
    import capo_workspaces.types.agentic_context_type


class AgenticContextSummary(TypedDict, closed=True):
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


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticContextSummary) -> dict:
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
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticContextSummary:
    out: AgenticContextSummary = {}  # type: ignore[typeddict-item]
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
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticContextSummary) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_workspaces.types.agentic_context_type

    out["ContextType"] = capo_workspaces.types.agentic_context_type.serialize_cbor(
        value["context_type"]
    )
    return out


def deserialize_cbor(data: dict) -> AgenticContextSummary:
    out: AgenticContextSummary = {}  # type: ignore[typeddict-item]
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
    return out
