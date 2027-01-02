"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#fleetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.fleet_summary

fleetSummaries: TypeAlias = list["capo_iotfleetwise.types.fleet_summary.FleetSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> fleetSummaries:
    import capo_iotfleetwise.types.fleet_summary

    out: fleetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.fleet_summary._deserialize_aws_json_1_0(item)
        )
    return out
