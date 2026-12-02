"""Generated from Smithy shape ``com.amazonaws.assurance#ControlKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_key

ControlKeyList: TypeAlias = list["capo_assurance.types.control_key.ControlKey"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlKeyList) -> list:
    import capo_assurance.types.control_key

    out: list = []
    for item in value:
        out.append(capo_assurance.types.control_key.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ControlKeyList:
    import capo_assurance.types.control_key

    out: ControlKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.control_key.deserialize_cbor(item))
    return out
