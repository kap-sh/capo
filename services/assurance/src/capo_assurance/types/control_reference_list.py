"""Generated from Smithy shape ``com.amazonaws.assurance#ControlReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_reference

ControlReferenceList: TypeAlias = list[
    "capo_assurance.types.control_reference.ControlReference"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlReferenceList) -> list:
    import capo_assurance.types.control_reference

    out: list = []
    for item in value:
        out.append(capo_assurance.types.control_reference.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ControlReferenceList:
    import capo_assurance.types.control_reference

    out: ControlReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.control_reference.deserialize_cbor(item))
    return out
