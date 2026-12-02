"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContextMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_metadata

AgenticContextMetadataList: TypeAlias = list[
    "capo_workspaces.types.agentic_context_metadata.AgenticContextMetadata"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticContextMetadataList) -> list:
    import capo_workspaces.types.agentic_context_metadata

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_context_metadata.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AgenticContextMetadataList:
    import capo_workspaces.types.agentic_context_metadata

    out: AgenticContextMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_context_metadata.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticContextMetadataList) -> list:
    import capo_workspaces.types.agentic_context_metadata

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.agentic_context_metadata.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AgenticContextMetadataList:
    import capo_workspaces.types.agentic_context_metadata

    out: AgenticContextMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_context_metadata.deserialize_cbor(item)
        )
    return out
