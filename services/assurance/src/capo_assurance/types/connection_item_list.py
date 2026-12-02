"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.connection_item

ConnectionItemList: TypeAlias = list[
    "capo_assurance.types.connection_item.ConnectionItem"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionItemList) -> list:
    import capo_assurance.types.connection_item

    out: list = []
    for item in value:
        out.append(capo_assurance.types.connection_item.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ConnectionItemList:
    import capo_assurance.types.connection_item

    out: ConnectionItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.connection_item.deserialize_cbor(item))
    return out


def redact_sensitive(value: ConnectionItemList) -> list[Any]:
    import capo_assurance.types.connection_item

    return [
        capo_assurance.types.connection_item.redact_sensitive(item) for item in value
    ]
