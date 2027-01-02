"""Generated from Smithy shape ``com.amazonaws.deadline#FleetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.fleet_summary

FleetSummaries: TypeAlias = list["capo_deadline.types.fleet_summary.FleetSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FleetSummaries:
    import capo_deadline.types.fleet_summary

    out: FleetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.fleet_summary._deserialize_json(item))
    return out
