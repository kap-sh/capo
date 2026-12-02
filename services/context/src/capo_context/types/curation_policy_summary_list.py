"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.curation_policy_summary

CurationPolicySummaryList: TypeAlias = list[
    "capo_context.types.curation_policy_summary.CurationPolicySummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CurationPolicySummaryList) -> list:
    import capo_context.types.curation_policy_summary

    out: list = []
    for item in value:
        out.append(capo_context.types.curation_policy_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CurationPolicySummaryList:
    import capo_context.types.curation_policy_summary

    out: CurationPolicySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.curation_policy_summary.deserialize_cbor(item))
    return out
