"""Generated from Smithy shape ``com.amazonaws.context#AcknowledgementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.acknowledgement_type

AcknowledgementList: TypeAlias = list[
    "capo_context.types.acknowledgement_type.AcknowledgementType"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AcknowledgementList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AcknowledgementList:
    return [item for item in data if item is not None]
