"""Generated from Smithy shape ``com.amazonaws.controltower#LandingZoneSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.landing_zone_summary

LandingZoneSummaries: TypeAlias = list[
    "capo_controltower.types.landing_zone_summary.LandingZoneSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LandingZoneSummaries:
    import capo_controltower.types.landing_zone_summary

    out: LandingZoneSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controltower.types.landing_zone_summary._deserialize_json(item))
    return out
