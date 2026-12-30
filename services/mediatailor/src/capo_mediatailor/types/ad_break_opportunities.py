"""Generated from Smithy shape ``com.amazonaws.mediatailor#AdBreakOpportunities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.ad_break_opportunity

AdBreakOpportunities: TypeAlias = list[
    "capo_mediatailor.types.ad_break_opportunity.AdBreakOpportunity"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AdBreakOpportunities:
    import capo_mediatailor.types.ad_break_opportunity

    out: AdBreakOpportunities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.ad_break_opportunity.deserialize_json(item))
    return out
