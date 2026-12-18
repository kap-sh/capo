"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#DeleteRouteRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.application_id
    import capo_migration_hub_refactor_spaces.types.environment_id
    import capo_migration_hub_refactor_spaces.types.route_id


class DeleteRouteRequest(TypedDict, closed=True):
    environment_identifier: (
        "capo_migration_hub_refactor_spaces.types.environment_id.EnvironmentId"
    )
    """<p>The ID of the environment to delete the route from.</p>"""
    application_identifier: (
        "capo_migration_hub_refactor_spaces.types.application_id.ApplicationId"
    )
    """<p>The ID of the application to delete the route from.</p>"""
    route_identifier: "capo_migration_hub_refactor_spaces.types.route_id.RouteId"
    """<p>The ID of the route to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRouteRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRouteRequest:
    out: DeleteRouteRequest = {}  # type: ignore[typeddict-item]
    if data.get("EnvironmentIdentifier") is not None:
        out["environment_identifier"] = data["EnvironmentIdentifier"]
    else:
        out["environment_identifier"] = ""
    if data.get("ApplicationIdentifier") is not None:
        out["application_identifier"] = data["ApplicationIdentifier"]
    else:
        out["application_identifier"] = ""
    if data.get("RouteIdentifier") is not None:
        out["route_identifier"] = data["RouteIdentifier"]
    else:
        out["route_identifier"] = ""
    return out
