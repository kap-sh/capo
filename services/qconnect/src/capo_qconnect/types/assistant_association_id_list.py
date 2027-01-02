"""Generated from Smithy shape ``com.amazonaws.qconnect#AssistantAssociationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.uuid_or_arn

AssistantAssociationIdList: TypeAlias = list[
    "capo_qconnect.types.uuid_or_arn.UuidOrArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssistantAssociationIdList) -> list:
    return list(value)
