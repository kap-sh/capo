"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.curation_policy_summary

CurationPolicySummaryList: TypeAlias = list[
    "capo_context.types.curation_policy_summary.CurationPolicySummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CurationPolicySummaryList:
    import capo_context.types.curation_policy_summary

    out: CurationPolicySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.curation_policy_summary._deserialize_cbor(item))
    return out
