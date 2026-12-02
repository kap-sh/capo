"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticContextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_agentic_context

WorkspaceAgenticContextList: TypeAlias = list[
    "capo_workspaces.types.workspace_agentic_context.WorkspaceAgenticContext"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceAgenticContextList) -> list:
    import capo_workspaces.types.workspace_agentic_context

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.workspace_agentic_context.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> WorkspaceAgenticContextList:
    import capo_workspaces.types.workspace_agentic_context

    out: WorkspaceAgenticContextList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_agentic_context.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceAgenticContextList) -> list:
    import capo_workspaces.types.workspace_agentic_context

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.workspace_agentic_context.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> WorkspaceAgenticContextList:
    import capo_workspaces.types.workspace_agentic_context

    out: WorkspaceAgenticContextList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_agentic_context.deserialize_cbor(item)
        )
    return out
