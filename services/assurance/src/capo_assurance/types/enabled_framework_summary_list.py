"""Generated from Smithy shape ``com.amazonaws.assurance#EnabledFrameworkSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.enabled_framework_summary

EnabledFrameworkSummaryList: TypeAlias = list[
    "capo_assurance.types.enabled_framework_summary.EnabledFrameworkSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EnabledFrameworkSummaryList:
    import capo_assurance.types.enabled_framework_summary

    out: EnabledFrameworkSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.enabled_framework_summary._deserialize_cbor(item)
        )
    return out
