"""Generated from Smithy shape ``com.amazonaws.assurance#ControlSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_summary

ControlSummaryList: TypeAlias = list[
    "capo_assurance.types.control_summary.ControlSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlSummaryList) -> list:
    import capo_assurance.types.control_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.control_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ControlSummaryList:
    import capo_assurance.types.control_summary

    out: ControlSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.control_summary.deserialize_cbor(item))
    return out
