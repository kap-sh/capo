"""Generated from Smithy shape ``com.amazonaws.support#CommunicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.communication

CommunicationList: TypeAlias = list["capo_support.types.communication.Communication"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CommunicationList:
    import capo_support.types.communication

    out: CommunicationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_support.types.communication._deserialize_aws_json_1_1(item))
    return out
