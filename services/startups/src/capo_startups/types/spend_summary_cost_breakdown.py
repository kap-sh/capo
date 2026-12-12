"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryCostBreakdown``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_startups.types.spend_summary_cost_breakdown_entry

SpendSummaryCostBreakdown: TypeAlias = list[
    "capo_startups.types.spend_summary_cost_breakdown_entry.SpendSummaryCostBreakdownEntry"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryCostBreakdown) -> list:
    import capo_startups.types.spend_summary_cost_breakdown_entry

    out: list = []
    for item in value:
        out.append(
            capo_startups.types.spend_summary_cost_breakdown_entry.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> SpendSummaryCostBreakdown:
    import capo_startups.types.spend_summary_cost_breakdown_entry

    out: SpendSummaryCostBreakdown = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_startups.types.spend_summary_cost_breakdown_entry.deserialize_cbor(
                item
            )
        )
    return out
