"""Generated from Smithy shape ``com.amazonaws.assurance#FrameworkSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.framework_summary

FrameworkSummaryList: TypeAlias = list[
    "capo_assurance.types.framework_summary.FrameworkSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FrameworkSummaryList) -> list:
    import capo_assurance.types.framework_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.framework_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> FrameworkSummaryList:
    import capo_assurance.types.framework_summary

    out: FrameworkSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.framework_summary.deserialize_cbor(item))
    return out
