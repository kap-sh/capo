"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContextLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id

AgenticContextLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_context_id.AgenticContextId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticContextLookupIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> AgenticContextLookupIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticContextLookupIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AgenticContextLookupIdList:
    return [item for item in data if item is not None]
