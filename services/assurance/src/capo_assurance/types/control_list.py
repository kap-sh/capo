"""Generated from Smithy shape ``com.amazonaws.assurance#ControlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control

ControlList: TypeAlias = list["capo_assurance.types.control.Control"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ControlList:
    import capo_assurance.types.control

    out: ControlList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.control._deserialize_cbor(item))
    return out
