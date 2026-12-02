"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.connection_filter

ConnectionFilterList: TypeAlias = list[
    "capo_assurance.types.connection_filter.ConnectionFilter"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionFilterList) -> list:
    import capo_assurance.types.connection_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.connection_filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ConnectionFilterList:
    import capo_assurance.types.connection_filter

    out: ConnectionFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.connection_filter.deserialize_cbor(item))
    return out
