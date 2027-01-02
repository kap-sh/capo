"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteLegAdditionalFeature``."""

from typing import Literal, TypeAlias

RouteLegAdditionalFeature: TypeAlias = Literal[
    "Elevation",
    "Incidents",
    "PassThroughWaypoints",
    "Summary",
    "Tolls",
    "TravelStepInstructions",
    "TruckRoadTypes",
    "TypicalDuration",
    "Zones",
    "Bookings",
    "IntermediateStops",
    "NextDepartures",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteLegAdditionalFeature) -> str:
    return value
