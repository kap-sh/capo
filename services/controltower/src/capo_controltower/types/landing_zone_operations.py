"""Generated from Smithy shape ``com.amazonaws.controltower#LandingZoneOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.landing_zone_operation_summary

LandingZoneOperations: TypeAlias = list[
    "capo_controltower.types.landing_zone_operation_summary.LandingZoneOperationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LandingZoneOperations:
    import capo_controltower.types.landing_zone_operation_summary

    out: LandingZoneOperations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_controltower.types.landing_zone_operation_summary._deserialize_json(
                item
            )
        )
    return out
