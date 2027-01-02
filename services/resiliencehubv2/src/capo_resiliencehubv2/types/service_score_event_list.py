"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceScoreEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_score_event

ServiceScoreEventList: TypeAlias = list[
    "capo_resiliencehubv2.types.service_score_event.ServiceScoreEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceScoreEventList:
    import capo_resiliencehubv2.types.service_score_event

    out: ServiceScoreEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.service_score_event._deserialize_json(item)
        )
    return out
