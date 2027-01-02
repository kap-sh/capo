"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#BatchGetEventIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchmemory.types.event_id

BatchGetEventIdList: TypeAlias = list["capo_opensearchmemory.types.event_id.EventId"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchGetEventIdList) -> list:
    return list(value)
