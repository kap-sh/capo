"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#DeleteRouteResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.application_id
    import capo_migration_hub_refactor_spaces.types.resource_arn
    import capo_migration_hub_refactor_spaces.types.route_id
    import capo_migration_hub_refactor_spaces.types.route_state
    import capo_migration_hub_refactor_spaces.types.service_id
    import capo_migration_hub_refactor_spaces.types.timestamp


class DeleteRouteResponse(TypedDict, closed=True):
    route_id: NotRequired["capo_migration_hub_refactor_spaces.types.route_id.RouteId"]
    """<p>The ID of the route to delete.</p>"""
    arn: NotRequired[
        "capo_migration_hub_refactor_spaces.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the route.</p>"""
    service_id: NotRequired[
        "capo_migration_hub_refactor_spaces.types.service_id.ServiceId"
    ]
    """<p>The ID of the service that the route belongs to.</p>"""
    application_id: NotRequired[
        "capo_migration_hub_refactor_spaces.types.application_id.ApplicationId"
    ]
    """<p>The ID of the application that the route belongs to.</p>"""
    state: NotRequired[
        "capo_migration_hub_refactor_spaces.types.route_state.RouteState"
    ]
    """<p>The current state of the route. </p>"""
    last_updated_time: NotRequired[
        "capo_migration_hub_refactor_spaces.types.timestamp.Timestamp"
    ]
    """<p>A timestamp that indicates when the route was last updated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteRouteResponse:
    out: DeleteRouteResponse = {}  # type: ignore[typeddict-item]
    if data.get("RouteId") is not None:
        out["route_id"] = data["RouteId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ServiceId") is not None:
        out["service_id"] = data["ServiceId"]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("LastUpdatedTime") is not None:
        import capo_migration_hub_refactor_spaces.types.timestamp

        out["last_updated_time"] = (
            capo_migration_hub_refactor_spaces.types.timestamp._deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    return out
