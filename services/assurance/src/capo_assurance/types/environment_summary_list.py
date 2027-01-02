"""Generated from Smithy shape ``com.amazonaws.assurance#EnvironmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.environment_summary

EnvironmentSummaryList: TypeAlias = list[
    "capo_assurance.types.environment_summary.EnvironmentSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EnvironmentSummaryList:
    import capo_assurance.types.environment_summary

    out: EnvironmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.environment_summary._deserialize_cbor(item))
    return out
