"""Generated from Smithy shape ``com.amazonaws.deadline#SessionsStatisticsResources``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_deadline.errors import SerializationError
from capo_deadline.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_deadline.types.fleet_ids
    import capo_deadline.types.queue_ids


class SessionsStatisticsResourcesQueueIdsMember(TypedDict, closed=True):
    queueIds: "capo_deadline.types.queue_ids.QueueIds"


class SessionsStatisticsResourcesFleetIdsMember(TypedDict, closed=True):
    fleetIds: "capo_deadline.types.fleet_ids.FleetIds"


SessionsStatisticsResources: TypeAlias = (
    SessionsStatisticsResourcesQueueIdsMember
    | SessionsStatisticsResourcesFleetIdsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SessionsStatisticsResources) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SessionsStatisticsResources: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "queueIds" in value:
        import capo_deadline.types.queue_ids

        return {
            "queueIds": capo_deadline.types.queue_ids._serialize_json(value["queueIds"])
        }
    elif "fleetIds" in value:
        import capo_deadline.types.fleet_ids

        return {
            "fleetIds": capo_deadline.types.fleet_ids._serialize_json(value["fleetIds"])
        }
    else:
        raise SerializationError("SessionsStatisticsResources: no variant present")
