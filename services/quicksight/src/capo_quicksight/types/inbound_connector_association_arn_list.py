"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorAssociationArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.arn

InboundConnectorAssociationArnList: TypeAlias = list["capo_quicksight.types.arn.Arn"]


# --- restJson1 ser/de ---
def serialize_json(value: InboundConnectorAssociationArnList) -> list:
    return list(value)


def deserialize_json(data: list) -> InboundConnectorAssociationArnList:
    return [item for item in data if item is not None]
