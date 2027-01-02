"""Generated from Smithy shape ``com.amazonaws.assurance#ControlReferenceDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_reference_detail

ControlReferenceDetailList: TypeAlias = list[
    "capo_assurance.types.control_reference_detail.ControlReferenceDetail"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ControlReferenceDetailList:
    import capo_assurance.types.control_reference_detail

    out: ControlReferenceDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.control_reference_detail._deserialize_cbor(item)
        )
    return out
