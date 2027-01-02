"""Generated from Smithy shape ``com.amazonaws.assurance#ControlKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_key

ControlKeyList: TypeAlias = list["capo_assurance.types.control_key.ControlKey"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ControlKeyList) -> list:
    import capo_assurance.types.control_key

    out: list = []
    for item in value:
        out.append(capo_assurance.types.control_key._serialize_cbor(item))
    return out
