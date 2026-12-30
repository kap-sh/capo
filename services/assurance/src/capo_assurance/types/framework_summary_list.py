"""Generated from Smithy shape ``com.amazonaws.assurance#FrameworkSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.framework_summary

FrameworkSummaryList: TypeAlias = list[
    "capo_assurance.types.framework_summary.FrameworkSummary"
]


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: list) -> FrameworkSummaryList:
    import capo_assurance.types.framework_summary

    out: FrameworkSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.framework_summary.deserialize_cbor(item))
    return out
