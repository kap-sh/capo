"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UserJourneySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.user_journey_summary

UserJourneySummaryList: TypeAlias = list[
    "capo_resiliencehubv2.types.user_journey_summary.UserJourneySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserJourneySummaryList:
    import capo_resiliencehubv2.types.user_journey_summary

    out: UserJourneySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.user_journey_summary._deserialize_json(item)
        )
    return out
