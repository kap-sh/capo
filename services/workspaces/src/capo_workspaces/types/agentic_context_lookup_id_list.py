"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContextLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_id

AgenticContextLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_context_id.AgenticContextId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgenticContextLookupIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticContextLookupIdList) -> list:
    return list(value)
