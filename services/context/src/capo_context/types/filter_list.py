"""Generated from Smithy shape ``com.amazonaws.context#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.filter

FilterList: TypeAlias = list["capo_context.types.filter.Filter"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FilterList) -> list:
    import capo_context.types.filter

    out: list = []
    for item in value:
        out.append(capo_context.types.filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> FilterList:
    import capo_context.types.filter

    out: FilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.filter.deserialize_cbor(item))
    return out
