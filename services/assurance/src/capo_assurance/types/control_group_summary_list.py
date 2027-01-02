"""Generated from Smithy shape ``com.amazonaws.assurance#ControlGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_group_summary

ControlGroupSummaryList: TypeAlias = list[
    "capo_assurance.types.control_group_summary.ControlGroupSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ControlGroupSummaryList:
    import capo_assurance.types.control_group_summary

    out: ControlGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.control_group_summary._deserialize_cbor(item))
    return out
