"""Generated from Smithy shape ``com.amazonaws.context#ReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.reference

ReferenceList: TypeAlias = list["capo_context.types.reference.Reference"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ReferenceList) -> list:
    import capo_context.types.reference

    out: list = []
    for item in value:
        out.append(capo_context.types.reference.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ReferenceList:
    import capo_context.types.reference

    out: ReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.reference.deserialize_cbor(item))
    return out
